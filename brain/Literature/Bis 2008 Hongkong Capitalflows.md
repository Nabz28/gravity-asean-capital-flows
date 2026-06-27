---
title: "Capital flows into and out of Hong Kong SAR: implications for monetary and financial stability"
authors: "Hong Kong Monetary Authority"
year: 2008
venue: "BIS Papers No 44"
type: literature-note
category: "Country Microstructure Index"
methods: [descriptive-BOP, narrative, VAR]
alpha: [A1, A3, A4, L1, L2]
markets: [HKG, CHN, USA]
relevance: 3
pdf: "research/papers/bis_2008_hongkong_capitalflows.pdf"
tags: [gravity/lit]
---

# HKMA 2008 — Capital Flows In/Out of Hong Kong SAR
> **One-line:** Under the HKD-USD currency board (LERS), HK runs huge gross two-way flows (inflows from −90% to +70% of GDP, outflows −80% to +90% of GDP 1998→2007) but tiny net balances; the binding adjustment variable is the Hibor-Libor spread, and IPO/H-share equity events are the dominant idiosyncratic HKD liquidity shock.

## Citation
Hong Kong Monetary Authority (2008). *Capital flows into and out of Hong Kong SAR: implications for monetary and financial stability.* In "Financial globalisation and emerging market capital flows", BIS Papers No 44, pp. 207–219.

## The question
How does the HKMA monitor capital flows in Hong Kong, and what do those flows imply for monetary and financial stability under the Linked Exchange Rate System? Two claims: (1) HK is NOT inundated by net inflows despite large gross flows; (2) HK-mainland China financial integration is now a key driver of flows and of local monetary volatility.

## Method & data
- **Descriptive / accounting**, not econometric. BOP statistics 1997–2007 (annual + quarterly from 1999), HK Census & Statistics Department; IMF Coordinated Portfolio Investment Survey; HKMA external-banking-transaction data as a proxy for HK-China bilateral flows (no bilateral BOP exists).
- Decomposes financial account into direct, portfolio, "other" (banking deposits/currency) investment; uses changes in HK banks' external claims/liabilities vis-à-vis the mainland to back out bilateral flows.
- Cites supporting VAR work (He, Leung & Ng 2007) on mainland shocks → Hibor.

## Key findings (with numbers)
- **Gross flows huge, net flows small:** inflows ranged −90% of GDP (1998) to +70% of GDP (first 3 quarters 2007); outflows −80% to +90% of GDP. Yet official reserve accumulation averaged <3% of GDP, and non-reserve financial account averaged **−7.5% of GDP** against a current-account surplus of **8.5% of GDP** — i.e. net capital OUTflows exceeded net inflows.
- **Portfolio outflows dominate net flows**, driven by HK's role as fund-raising hub for mainland firms: HK equity portfolio investment INTO mainland China rose from ~HKD 44bn-equiv to **HKD 271bn (USD 34.8bn) by 2005, >6× the 2001 level**. H-share IPO funds raised jumped from **HKD 6bn (2001) to HKD 290bn (2006)**.
- **China-related direct investment** is the largest two-way DI channel (HKD 167bn HK→China outward, HKD 109bn China→HK inward in 2006).
- **Exchange rate vs flows:** under LERS (HKD 7.75–7.85 convertibility zone post-May-2005 "three refinements"), two-way HKD flows were roughly balanced 2003–2007; IPO bunching in Oct 2007 forced the HKMA to sell HKD. Hibor-Libor spread is bounded by the convertibility-zone width (≤127bp per Genberg et al. 2007).
- **Mainland shocks now move Hibor:** a VAR (controlling for US variables) shows an unexpected rise in mainland policy rate / output / money supply produces a positive hump-shaped effect on 3-month Hibor; US shocks still dominate but China's share is rising.
- IPO subscription money causes sharp M3 and margin-lending spikes (lending to stockbrokers +35.6% and +11.9% in Q2/Q3 2007).

## Mechanism
The currency board fixes the exchange rate, so capital flows transmit to **interest rates (Hibor) and the aggregate balance, not the spot rate**, except at the convertibility-zone edges. Equity-market events — mainland IPOs, H-share settlement, margin lending — are the main idiosyncratic shock to HKD liquidity, periodically pushing short rates (even into negative Exchange-Fund-paper yields) and forcing intra-zone HKMA operations. Increasing HK-China integration imports mainland macro shocks into HK money markets.

## -> Gravity application
- **L2 regime input for the HKG node:** Gravity must encode that HK is a *currency-board* country. Detected cross-border flow into/out of HKD shows up in the **Hibor-Libor spread and aggregate balance, NOT in HKD/USD** (which is pinned 7.75–7.85). So for HK the flow-sensor (L1) should read the rates channel and the position within the convertibility zone, not FX returns.
- **A4 mechanical-flow calendar:** mainland IPO/H-share issuance dates are scheduled, large, mechanical HKD-liquidity events (subscription bunching → rate spikes → repatriation). These are exactly A4-style mechanical flows Gravity can pre-register and trade the rate/liquidity consequence of.
- **A3 spillover wiring:** the He-et-al VAR result (mainland policy/output/money → Hibor, controlling for US) gives Gravity a concrete CHN→HKG lead-lag edge for the rates channel; combine with the US→HKG dominance to weight a two-source spillover.
- Concrete rule: for HKG, define the tradable as the Hibor-Libor spread / convertibility-zone location; flag IPO-settlement windows as mechanical liquidity regimes; route detected mainland macro surprises into the HK rates signal.

## Limitations & caveats
- **Purely descriptive policy paper** — no coefficients, no t-stats, no Sharpe, no backtest of its own. The quantitative content is borrowed from cited HKMA working papers.
- BOP data are ex-post and lagged; the paper itself stresses BOP "does not capture two-way flows" and is unsuitable for real-time monetary analysis — a caution Gravity should heed for any BOP-based sensor.
- 1998–2007 sample; pre-CNH-market, pre-Bond-Connect — the integration channels described are now much larger/different.
- The "10% of mainland outflows captured by HK" estimate is a forecast from another paper, not a result here.

## Verdict
**Supporting (institutional/structural).** Not an alpha paper, but essential structural plumbing for the HKG node: it tells Gravity that under the currency board the flow signal lives in rates not FX, and it names the mechanical (IPO) and spillover (mainland-macro) channels to exploit. Use it to configure the HK regime layer, not as a standalone signal source.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
