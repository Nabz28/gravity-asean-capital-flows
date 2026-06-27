---
title: "Singapore Bond Market Guide 2016 — Chapter III: Characteristics of the Singapore Bond Market"
authors: "ASEAN+3 Bond Market Forum (ABMF) / Asian Development Bank Consultants for SF1"
year: 2016
venue: "ADB / ASEAN+3 Bond Market Forum — Singapore Bond Market Guide 2016"
type: literature-note
category: "Country Microstructure Index"
methods: [institutional-reference, market-structure-mapping]
alpha: [A4, L1, L4]
markets: [SGP]
relevance: 2
pdf: "research/papers/abmf_2016_singapore_bond_market_structure.pdf"
tags: [gravity/lit]
---

# ABMF 2016 — Singapore Bond Market Structure (ADB Bond Market Guide)
> **One-line:** Not a research paper but the canonical *plumbing map* of the SGD bond market — SGS issued by **uniform-price auction to 13 Primary Dealers only** (investors cannot bid directly), foreign entities supply **>25% of annual issuance**, and total outstanding was **SGD 387.8bn at end-2015** (47% govt incl. MAS bills, 33.5% SGD-corp, 19.2% FCY) — i.e. it tells Gravity *where* and *through whom* cross-border bond flow physically enters Singapore.

## Citation
ASEAN+3 Bond Market Forum / Asian Development Bank (2016). "Singapore Bond Market Guide 2016, Chapter III: Characteristics of the Singapore Bond Market." Manila: ADB.

## The question
Not an empirical question — this is an institutional reference guide. Its purpose: document the legal definitions, instrument types, issuance/auction mechanics, listing, trading venues, pricing infrastructure, and participant roles of the Singapore bond market so cross-border issuers and investors can operate in it.

## Method & data
- **Type:** descriptive/legal reference (no econometrics, no coefficients). Sources are the Securities and Futures Act (SFA), Companies Act, MAS notices, SGX rulebooks, and AsianBondsOnline/Bloomberg statistics as of end-2015.
- Maps: securities definitions; SGS (T-bills 1Y zero-coupon; bonds 2/5/10/20/30Y fixed semiannual coupon); MAS bills (4-week to 3-month, since Apr 2011); Singapore Savings Bonds (10Y, retail, non-tradable, since Oct 2015); statutory-board (HDB, LTA, PUB) and GLC corporate paper; auction conduct; primary/secondary market venues; settlement (MEPS+ for SGS, CDP for corporates, DVP/RTGS).

## Key findings (with numbers)
- **Market segmentation, outstanding end-Dec-2015 (Table 3.2):** total **SGD 387.84bn** — Govt debt securities SGD 183.2bn (47.23%: govt bonds 25.06%, MAS bills 19.98%, T-bills 2.19%); SGD corporate SGD 130.0bn (33.52%, of which statutory-board 6.93%); FCY-denominated SGD 74.64bn (19.24%, ≈ USD 52.79bn).
- **Auction mechanics (Table 3.3):** uniform-price (cut-off yield = highest accepted yield), bids on a yield basis, **only ~13 Primary Dealers** submit; Primary Dealer max allotment 30% of issue, non-PD 15%; noncompetitive bids capped at 40% of issue size; settlement ~3 business days, DVP via MEPS+. Investors (incl. nonresidents) cannot bid directly.
- **Foreign supply:** "over a quarter of total annual issuance" comes from foreign entities (supranationals, foreign corporations, financial institutions) — Singapore is "one of the most international bond markets in Asia."
- **Tax/structural pulls for flow:** Primary Dealers get tax exemption on SGS trading income; SGX Wholesale Bonds Market lists in 20+ currencies; SGS carries no listing requirement; no withholding-tax frictions described that would block nonresident participation.

## Mechanism
Cross-border flow into SGD bonds is *intermediated*: nonresidents must transact through Primary Dealers (primary) or OTC dealers / SGX Bond Pro (secondary). The instrument supply that absorbs safe-haven inflow is overwhelmingly SGS + MAS bills (the AAA, liquid, benchmark assets). The market is OTC-dominated with no resident pricing agency until Bloomberg/Markit (2012) and SGX Evaluated Bond Price (2015) added end-of-day marks — so observable *price* signals are thinner than *quote* signals.

## -> Gravity application
**Supporting infrastructure note for L1/L4, not a signal source.** Concretely:
- **L1 flow-sensor (where to look):** confirms that SGS + MAS bills are the absorbing assets for cross-border bond flow into Singapore, so Gravity's SGP bond-flow proxy should track SGS benchmark yields (2/5/10Y) and the foreign-holder share of SGS, not the thin corporate tape.
- **A4 (mechanical/index flows):** documents that SGS sits in WGBI / Barclays Global Aggregate / JPM WGBI (cross-ref BIS 2012) — index membership is the rebalancing channel; the guide tells us the eligible instrument universe.
- **L4 execution realism:** the 13-Primary-Dealer auction bottleneck and OTC-only corporate trading mean Gravity can realistically *trade the price consequence* of flow only via SGS / SGX-listed instruments / SGD FX, not illiquid corp bonds — a constraint on the tradable leg.
- Use as the SGP **Country Dossier** structural appendix (settlement, tax, venue, participant list).

## Limitations & caveats
- **Not research:** zero identification, zero estimated effects, point-in-time (end-2015) statistics with limited shelf life (the guide itself disclaims this).
- No flow-vs-return analysis, no foreign-holder time series, no event study — cannot source any alpha claim from it.
- Descriptive of *plumbing* only; says nothing about whether flow predicts price.

## Verdict
**Peripheral.** Valuable as the SGP microstructure/dossier reference (instrument universe, auction bottleneck, settlement, foreign-issuer share) that tells Gravity *what is tradable and through whom*, but it contains no empirical result and feeds no signal directly. Keep as structural context for the SGP leg.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
