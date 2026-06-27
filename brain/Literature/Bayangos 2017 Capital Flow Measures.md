---
title: "Capital Flow Measures and Domestic Macro Prudential Policy in Asian Emerging Economies: Have These Been Effective?"
authors: "Veronica B. Bayangos (Bangko Sentral ng Pilipinas / BIS visiting economist)"
year: 2017
venue: "BSP Working Paper Series No. 2017-01"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [dynamic-panel-GMM, Arellano-Bover, Blundell-Bond, panel-cointegration, HP-filter, event-database]
alpha: [A1, A5, L1, L2]
markets: [CHN, HKG, IND, IDN, KOR, MYS, PHL, SGP, THA]
relevance: 3
pdf: "research/papers/bayangos_2017_capital_flow_measures.pdf"
tags: [gravity/lit]
---

# Bayangos 2017 — Capital Flow Measures & Macroprudential Policy in Asian EMs
> **One-line:** Across 9 Asian EMs (2004Q1–2015Q4, dynamic-panel GMM), tightening capital-inflow restrictions and domestic macroprudential policy both *significantly curb* real bank credit, housing credit and house prices — and the key channel is **cross-border bank loans & deposits** (the CCFI×BTCLAIMS interaction is negative and significant, e.g. −0.001 to −0.008), confirming that cross-border bank flows are the conduit through which inflows feed domestic credit and asset prices.

## Citation
Bayangos, V. B. (2017). *Capital Flow Measures and Domestic Macro Prudential Policy in Asian Emerging Economies: Have These Been Effective?* BSP Working Paper Series No. 2017-01, Bangko Sentral ng Pilipinas (prepared as BIS Visiting Research Economist, Hong Kong SAR). JEL: C50, E52, E58, F41.

## The question
Are cyclical capital-flow measures (CFMs) and domestic macroprudential policy effective at restraining real bank credit, real housing credit and real house prices in Asian EMs? Do CFMs work *through* cross-border flows? And is monetary-policy reaction still relevant when CFMs + macroprudential policy are already in place?

## Method & data
- **Sample:** 9 Asian EMEs (China, Hong Kong, India, Indonesia, Korea, Malaysia, Philippines, Singapore, Thailand), 2004Q1–2015Q4, quarterly panel.
- **Estimator:** dynamic-panel GMM (Arellano-Bover 1995 / Blundell-Bond 1998), first-difference / orthogonal-deviation to handle cross-section fixed effects; Arellano-Bond serial-correlation tests pass; Kao + Johansen-Fisher panel cointegration in levels.
- **Novel hand-built databases:** (i) 232 capital-inflow controls by instrument → 84 *tightening* episodes (CCFI dummy = 1); (ii) DMAPAD index of domestic macroprudential actions (LTV, DSTI, RR, housing taxes) — 207 tightening episodes; (iii) STER index of sterilization episodes — 199 episodes; (iv) CBRI = central-bank policy-rate index combined with macroprudential/RR action.
- **Dependent variables:** log real bank credit to non-financial sector (RCRE), log real housing credit (RHOU), log real house prices (RRRP). Key regressor: **CCFI × BTCLAIMS** (tightening interacted with cross-border loans+deposits). Four-quarter (Kuttner-Shim) lag windows used.

## Key findings (with numbers)
- **CFMs work, and through cross-border bank flows.** CCFI direct effects: RCRE −0.034*, RHOU −0.011*, RRRP −0.003**. The **CCFI×BTCLAIMS interaction is negative and significant** across all three: RCRE −0.001 to −0.008, RHOU −0.003, RRRP −0.001 — i.e. tightening bites *via* cross-border loans and deposits. "Narrowly-defined capital flows are more likely to find effectiveness."
- **Macroprudential policy (DMAPAD) is independently effective:** RCRE −0.041*, RHOU −0.010**, RRRP −0.005** — biggest *negative* impact is on house prices.
- **Real exchange-rate appreciation drives credit/prices** (positive sign): RBER coefficient on RCRE +0.588* (1-qtr lag), on house prices positive — REER appreciation pushes up bank credit and property prices, consistent with the asset-price/co-movement channel.
- **Monetary-policy complementarity:** CBRI (rate hike + macroprudential) coefficients negative — RCRE −0.085*, RHOU −0.086**, RRRP −0.069**. BUT when monetary + macroprudential + CFMs are all combined, the significance of any one policy disappears (overdetermination).
- **Cycle controls negative** (Table 6): tightening effects survive after removing the HP-filtered cyclical component, so the result is policy, not just the turning of the cycle.
- **Scale facts:** 9-EM FX reserves rose USD 1.5tn → 5.4tn (2004–15); India imposed the most controls (44.8%), then Malaysia (18.5%), China (12.9%); the **Philippines imposed no cyclical inflow measures** over the sample.

## Mechanism
Surges in capital inflows lower yields and expand bank funding (especially via cross-border bank loans/deposits), feeding domestic credit and, in markets with non-resident property demand, house prices; REER appreciation amplifies this through the asset-price channel. Tightening inflow controls + macroprudential limits choke the cross-border-bank conduit, and sterilization mops up the FX-intervention liquidity. Policies are most powerful when they *reinforce* (not offset) the monetary stance.

## -> Gravity application
Feeds the **L1 flow-sensor** and **L2 regime-detector**, and the ASEAN Country Dossiers:
- **A1 (flow-momentum):** quantifies that **cross-border bank loans & deposits (BTCLAIMS)** are the transmission channel from inflows to domestic credit and asset prices — so for ASEAN markets Gravity's flow proxy should include the BIS cross-border bank-claims series, and the price-consequence target should include domestic credit growth and property prices, not just FX/equity.
- **A5 / L2 (carry + risk-switch, regime):** the CCFI/DMAPAD/STER episode databases are a ready-made **policy-action calendar** — flag tightening/sterilization quarters as reaction-function regimes that blunt the price consequence of detected inflows (especially CHN, IND, MYS, THA, which intervene heavily; PHL effectively never imposed cyclical controls, so its flow→price pass-through should be cleaner).
- **REER → credit/price coefficient** (RBER +0.588 on RCRE) supports using real-exchange-rate appreciation as a *co-detected* flow signal rather than an independent forecast variable.

## Limitations & caveats
- CFM/macroprudential measures are **binary dummies** (presence/absence), not intensities — coarse, and judgment-laden in classifying "tightening."
- Quarterly, low-frequency panel — useless for the high-frequency price-consequence trading Gravity actually does; this is a *macro-context* paper, not a signal generator.
- Simultaneity/endogeneity is the central hazard (controls tighten *when* inflows surge); GMM mitigates but cannot fully resolve it.
- Some coefficients flip sign or lose significance across specs (e.g. DMAPAD +0.126 on RHOU in one model) — fragile.
- Philippines housing/credit data spliced from IFS/CEIC (not BIS) — measurement heterogeneity across the 9 countries.

## Verdict
**Supporting.** Authoritative, well-identified evidence that **cross-border bank flows are the channel** from inflows to ASEAN domestic credit and asset prices, with a hand-built policy-episode calendar that Gravity can reuse as a regime/reaction-function overlay. Not a tradable high-frequency signal, but a strong calibration and context input for the ASEAN flow-sensor and the L2 regime-detector.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Research Foundation]] · [[Feasibility Verdict]]
