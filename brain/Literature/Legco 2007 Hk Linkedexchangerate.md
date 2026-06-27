---
title: "Hong Kong's Linked Exchange Rate System (HKMA Background Brief)"
authors: "Hong Kong Monetary Authority (Joseph Yam, foreword)"
year: 2007
venue: "HKMA Background Brief / LegCo reference (2nd ed., orig. Nov 2005)"
type: literature-note
category: "Country Microstructure Index"
methods: [institutional-description, narrative]
alpha: [A5, L2]
markets: [HKG, USA]
relevance: 2
pdf: "research/papers/legco_2007_HK_linkedexchangerate.pdf"
tags: [gravity/lit]
---

# HKMA 2007 — Hong Kong's Linked Exchange Rate System
> **One-line:** The institutional rulebook for the HKD currency board: the HKD is pinned to USD at 7.80 inside a hard 7.75–7.85 convertibility zone, so cross-border flows are absorbed by the **monetary base and interest rates, never the spot rate** — the structural fact that tells Gravity the HKG flow signal lives in rates, not FX.

## Citation
Hong Kong Monetary Authority (2005, 2nd ed.; circulated 2007). *Hong Kong's Linked Exchange Rate System.* HKMA Background Brief No. 1, foreword by Joseph Yam, Chief Executive, HKMA.

## The question
Explanatory/institutional, not empirical: what is the HKD Linked Exchange Rate System (LERS), how does the currency-board mechanism work, why is it right for Hong Kong, and what are its limitations and the alternatives?

## Method & data
- **Institutional description / policy narrative.** No data analysis or econometrics. Historical exchange-rate-regime table, qualitative discussion of the currency-board automatic-adjustment mechanism, FAQ.

## Key findings (with numbers)
- **The peg:** HKD linked to USD at **HK$7.80/US$** since 17 Oct 1983. The **18 May 2005 "three refinements"** added a strong-side Convertibility Undertaking at **7.75** (HKMA buys USD) and shifted the weak-side to **7.85** (HKMA sells USD), creating a symmetric **7.75–7.85 convertibility zone** around 7.80.
- **Currency-board rule:** the *entire* HK monetary base (Certificates of Indebtedness backing banknotes, govt notes/coin, the Aggregate Balance, Exchange Fund Bills & Notes) is **fully USD-backed** at 7.80. Reserves were US$122.8bn (Sep 2005), >6× currency in circulation.
- **Automatic adjustment:** capital inflow → board sells HKD → monetary base expands → HK interest rates fall; capital outflow → board buys HKD → base contracts → rates rise. So **interest rates, not the exchange rate, absorb flows.** Discount Window base rate set off the US Fed funds target + Hibor.
- **Cost named explicitly:** LERS surrenders independent monetary policy — HK imports US rates even when cycles diverge (e.g. US hikes during a HK recession). Adjustment to shocks must come via internal price/cost (wage/property) deflation, not the currency.
- **Resilience claim:** HKD held through 1987 crash, 1990 Gulf War, 1992 ERM turmoil, 1994/95 Mexico, 1997/98 Asian crisis; HKD was the only freely-convertible regional currency to withstand the Asian crisis.

## Mechanism
A textbook currency board: a credible, fully-reserve-backed, rule-based commitment to convert HKD↔USD at a fixed rate removes exchange-rate risk and pins the spot rate. The price of that pin is that all the adjustment to capital flows happens through the quantity of base money and hence **short-term interest rates (Hibor) and the position of spot within the 7.75–7.85 band**, with the HKMA's convertibility undertakings as the hard boundaries.

## -> Gravity application
- **Foundational L2 regime parameter for the HKG node — same conclusion as the BIS-2008 HK paper, stated from the rulebook side.** Gravity MUST hard-code that for HKG the FX channel is dead: HKD/USD cannot move outside 7.75–7.85, so detected cross-border flow shows up in **Hibor (and the Hibor-Libor spread) and in the aggregate balance / spot's location within the band**, not in FX returns. Any FX-return flow-sensor would see noise pinned at the peg.
- **A5 carry / risk-switch wiring:** because HK imports US rates by construction, the HKD node is a *pure US-rate-follower* — useful as the "risk-free anchor" leg in carry/risk-switch designs and as a control for US monetary spillover when reading other Asian nodes.
- **Tradable boundary signal:** the 7.75 and 7.85 convertibility undertakings are *known, hard* trigger levels. When spot approaches a band edge, a convertibility-undertaking-driven mechanical liquidity injection/withdrawal is imminent — a deterministic L2 regime flip Gravity can detect (spot-in-band as a state variable) and trade the rate consequence of.
- Concrete rule: for HKG set FX-flow sensitivity to ~0; make the tradable the Hibor-Libor spread and spot's position in 7.75–7.85; treat band-edge approach as an imminent mechanical-operation regime.

## Limitations & caveats
- **Not research** — an official explanatory brief with a clear pro-peg advocacy stance (Yam foreword); the "resilience" and "best option" claims are assertions, not tested results.
- No data, no coefficients, no falsifiable hypothesis; everything quantitative (reserves, dates, band levels) is institutional fact, not estimation.
- 2005/2007 vintage — pre-dates the CNH market and the RMB-internationalisation channels that now also drive HK flows; the brief barely anticipates them (FAQ only).
- Says nothing about *how fast* or *how much* rates move per unit flow — that elasticity must come from the empirical HK papers (BIS 2008, He et al.), not here.

## Verdict
**Peripheral-but-foundational.** Tied with the HKMA-2025 bond bulletin as lowest-alpha in the batch, but it earns its keep as the canonical statement of the *one structural fact Gravity cannot get wrong about Hong Kong*: under the currency board, flow → rates, not FX. Use it to set the HKG regime layer (FX-sensitivity ≈ 0, trade the rates/band channel); pull the flow→rate magnitudes from the empirical HK papers.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
