---
title: "Capital flows and effects on financial markets in Korea: developments and policy responses"
authors: "Byung Chan Ahn (Bank of Korea)"
year: 2008
venue: "BIS Papers No. 44"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [descriptive, balance-of-payments-accounting, correlation]
alpha: [A4, A5, L1, L2]
markets: [KOR]
relevance: 3
pdf: "research/papers/bok_bis44_capital_flows_korea.pdf"
tags: [gravity/lit]
---

# Ahn (BoK) 2008 — Capital Flows & Korean Financial Markets

> **One-line:** A central-bank field guide to the *plumbing* of Korean flows — the dominant channel through 2006–07 was not equity (foreigners net-SOLD equities **−$52.4bn** over 2006–07) but a **CIP-arbitrage bond-and-bank-borrowing carry loop**: exporter/AMC forward-dollar selling drove the CRS swap rate to **−1.40%** vs a −0.14% rate differential (a −1.26% arbitrage gap), pulling **+$32.2bn foreign KTB buying in 2007** and **+$37.1bn net bank borrowing 2006–07**.

## Citation
Ahn, B.C. (2008). "Capital flows and effects on financial markets in Korea: developments and policy responses." *BIS Papers No. 44*, pp. 305–320. Bank of Korea, International Department.

## The question
Descriptive/policy, not a hypothesis test: (1) How did Korea's capital flows evolve and re-compose after the 1997 crisis and float? (2) How did those flows transmit into the stock, deposit and FX markets? (3) What were the BoK/MOSF policy responses (FX flexibility, sterilization via MSBs, macroprudential)?

## Method & data
- **Data:** Bank of Korea balance-of-payments, Korea Exchange, FSS. Annual, **1991–2007** (some series 2000–2007). No econometrics — accounting decomposition, ratios, and a handful of correlations.

## Key findings (with numbers)
- **Gross flows exploded:** gross inflows from a $23.5bn/yr 2002–05 average to **$59.5bn (2006)** and **$84.7bn (2007)**; gross outflows $13.7bn/yr → $38.4bn → $76.1bn.
- **Composition flipped from equity to bonds + bank-borrowing.** Foreign equity investment went **negative**: −$8.4bn (2006), **−$28.7bn (2007)** (IBs/hedge funds selling to cover subprime losses). Foreign **bond** investment surged **+$52.1bn in 2007**; bank borrowings rose to **59.4% of total inflows** post-2006.
- **The carry/arbitrage engine (key mechanism):** the FX swap rate fell to **−0.77% (2006), −1.40% (2007)** while the domestic-foreign rate differential was only −0.51% / −0.14% — an arbitrage gap (A−B) of **−0.26% / −1.26%**. This made it profitable for foreign bank branches to borrow USD, swap to KRW, and buy KTBs/MSBs. Foreign net KTB buying: **$0.6bn (2005) → $1.5bn (2006) → $32.2bn (2007)**; foreign bank-branch net bond buying **+$17.4bn (2006), +$13.8bn (2007)**.
- **Foreigners' grip on yields tightened:** correlation of foreign-ownership ratio with the KTB-yield-minus-call-rate gap moved from **+0.06 (2000–04) to −0.15 (2005–07)** — rising foreign ownership compresses the term spread.
- **Equity-market integration:** 1999–2006 KOSPI correlation with Nasdaq **0.72**, Dow **0.61**. Foreign shareholding peaked at **40.1% (2003)**, ~30.9% end-2007.
- **FX consequence:** KRW appreciated **+38.9% vs USD over 2002–07** (annual-avg basis); spot FX turnover grew 30%/yr to $18.8bn/day (2007). BoK sterilized via MSBs (MSB/M2 peaked 15.2% in 2005).

## Mechanism
Post-float liberalization + a persistent current-account surplus created chronic KRW-appreciation pressure. Exporters (esp. shipbuilders) and AMCs forward-sold dollars to hedge; banks squared the resulting short-forward book by borrowing USD short-term and swapping, which collapsed the swap rate below the cash-rate differential, opening a CIP-violation arbitrage that **pulled foreign bond inflows mechanically** — a flow driven by hedging-demand microstructure, not by a yield view. This is exactly the kind of structural, detectable, non-forecast flow Gravity targets.

## -> Gravity application
A **mechanism/feature reference for the Korea node**, mapping the real channels to alpha sources (it is descriptive, so it informs feature design, not a coefficient).
1. **A5 carry + CIP-deviation sensor (best use):** the swap-rate-minus-rate-differential gap (A−B) is a concrete, observable **carry/arbitrage signal** — when the CRS basis blows out below the cash differential, expect mechanical foreign KTB inflows. Build this as an L1 feature for the Korea bond node.
2. **L1 channel decomposition:** Gravity must not proxy "foreign flow into Korea" by equity alone — over 2006–07 equity was a large *outflow* while bonds/bank-borrowing were the inflow. Separate equity, bond, and bank-FX-borrowing legs.
3. **A4 hedging-flow driver:** exporter/AMC forward-dollar selling is a quasi-mechanical, seasonally/structurally predictable FX-supply force — a candidate detectable-flow feature distinct from speculative flow.
4. **L2 regime:** the equity-Nasdaq correlation (0.72) and the subprime-driven equity dumping show Korea's foreign-equity leg is a global-risk beta — useful for risk-on/off regime gating, while the bond leg follows the swap basis.

## Limitations & caveats
- **Purely descriptive central-bank note** — no regressions, no identification, no t-stats; correlations are simple and in-sample.
- Ends in 2007 — pre-GFC; the carry/swap-basis dynamics it describes inverted violently in 2008 (covered by the companion BIS73 note).
- BoP accounting can't separate price effects from flow effects, nor causality from co-movement.
- Policy-advocacy framing (justifies BoK's "accept appreciation + sterilize" stance); the "not a sell-Korea trend" reading of foreign equity selling is interpretive.

## Verdict
**Supporting** — low on identification but genuinely useful as the institutional map of *how* foreign money actually enters Korea (swap-basis carry into bonds + bank FX borrowing, not equity), which directly shapes Gravity's Korea L1 feature set and points to the CRS-basis as an A5 carry signal. Trade the detected bond/swap-basis flow; treat the equity leg as a separate global-risk beta.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
