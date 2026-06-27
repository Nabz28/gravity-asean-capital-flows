---
title: "Foreign Exchange Intervention and Exchange Rate Volatility in Peru"
authors: "Alberto Humala, Gabriel Rodríguez"
year: 2009
venue: "Banco Central de Reserva del Perú, Working Paper DT N° 2009-008"
type: literature-note
category: "Country Microstructure Index"
methods: [Markov-switching-VAR, regime-switching-AR, time-series]
alpha: [A2, L2]
markets: [PER]
relevance: 2
pdf: "research/papers/castillo_2009_passthrough_dollarization.pdf"
tags: [gravity/lit]
---

# Humala & Rodríguez 2009 — FX Intervention & Exchange-Rate Volatility in Peru
> **One-line:** Peru's PEN exchange rate lives in two Markov regimes (calm vs crisis-driven high-volatility), and BCRP intervention is consistent with damping volatility — but post-2004 intervention shifted to almost-exclusively USD *purchases* roughly 10x larger and more frequent, looking like level-defense rather than pure volatility-smoothing.

## Citation
Humala, A. and Rodríguez, G. (2009). *Foreign Exchange Intervention and Exchange Rate Volatility in Peru.* BCRP Working Paper DT N° 2009-008, April 2009. (NB: the manifest filename "castillo_2009_passthrough_dollarization" is mislabeled — this paper is by Humala & Rodríguez and is about FX intervention/volatility, not pass-through.)

## The question
Is BCRP foreign-exchange intervention in Peru empirically consistent with its stated goal of reducing *excess* exchange-rate volatility, or is it driven by other factors (e.g. defending an exchange-rate level, interest-rate spread, deviation of FX from trend)?

## Method & data
- **Univariate regime-switching AR:** MS(M)-AR(p) (Krolzig 1997) on each of: exchange-rate changes, BCRP net purchases, changes in net international position, and interest-rate spread. Captures shifts in mean, variance and persistence.
- **Multivariate MS-VAR:** MSIH(2)-VAR(1) (intercept + heteroskedastic variance regime-dependent) on two variable sets — (i) FX change, net international position change, interest-rate spread (currency-pressure block); (ii) FX change + intervention amount (direct intervention block).
- Identification via Blanchard-Quah-style and Markov transition probabilities; they deliberately *avoid* event studies because Peru intervenes so frequently it is impossible to isolate a single day/episode.
- **Data:** daily / weekly / monthly average bid-ask PEN/USD; interest-rate spread = domestic interbank − foreign interbank; net international position (USD millions) as reserve proxy; intervention = USD-million net purchases/sales. Sample **1994–2007** (some splits 1994–2003 to exclude the 2002 inflation-targeting break).

## Key findings (with numbers)
- **Two clear FX regimes** over 1994–2007: high-volatility episodes map to the 1990s crises (Mexico 1994:8–1995:3; Asia/Brazil/Russia 1997:10–2000:5) and the 2005:9–2006:5 election-uncertainty window; low-volatility otherwise.
- **Intervention regime shift = structural break, not symmetric cycling:** regime 1 (to ~Nov 2003) had both purchases and sales; regime 2 (2004→) is "almost exclusively purchases at a much larger scale." In the net-purchases equation the post-2004 regime has an average **~10x larger** and an error variance **~6x larger** than the pre-2003 regime.
- **Interest-rate-spread break dominates** the currency-pressure VAR — the 2002 inflation-targeting adoption swamps other regime shifts; raising VAR regimes doesn't fix it, so they re-run on 1993–2003 to recover clean low/high-volatility alternation.
- **Intervention vs volatility correlation is negative** (intervention rises with volatility) in both regimes, consistent with the volatility-reduction goal — but counterintuitively the contemporaneous correlation *weakens* in the more volatile post-2004 regime. In the 1994–2003 cut, negative correlation *strengthens* in the high-volatility regime (intervention more efficient under more uncertainty).
- **Conclusion:** evidence is consistent with the reduced-volatility objective, but distance of FX from trend (level) also motivates larger intervention; the spread effect is mixed (insignificant full-sample, significant post-policy-change).

## Mechanism
In a highly dollarized economy (~43% of credit in USD), sharp FX moves create balance-sheet effects that threaten the inflation target, so BCRP intervenes to cap *excess* volatility (fear-of-floating, Calvo-Reinhart). Markov regimes formalize that the FX process itself is nonlinear — calm periods of mean-reversion punctuated by crisis-driven high-variance states tied to global risk-off and domestic political stress.

## -> Gravity application
Modest, **L2 regime-detector** value for the Peru country dossier and **A2/A5 risk-switch** logic:
- The MSIH(2)-VAR confirms PEN volatility is genuinely **two-state (calm vs risk-off)**, with high-vol states pinned to *global* crises (Mexico/Asia/Russia) — exactly the regime variable Gravity's L2 needs to gate flow-based signals. The mapping of high-vol regimes to identifiable global events supports a detect-the-regime-then-trade design.
- **Caution for Gravity's "detect, never forecast" rule:** this paper documents that BCRP intervention is a large, discretionary, reactive force on PEN — a confound for any Peru FX flow signal. Gravity should treat heavy-intervention regimes (post-2004 purchase-dominant) as periods where price ≠ free-float flow signal and down-weight FX-level alpha accordingly.
- The interest-rate-spread structural break (2002 IT adoption) is a reminder to segment Peru samples around the 2002 policy regime.

## Limitations & caveats
- Purely descriptive/consistency check — **does not test intervention effectiveness** (authors flag this as future work).
- No flow data and no microstructure; intervention is aggregate net purchases.
- Old sample (ends 2007), pre-GFC; little direct cross-border-flow content — intervention is the focus, not portfolio flows.
- Mislabeled in the manifest, so easy to over-weight; it is a country-microstructure/regime paper, not a flow paper.

## Verdict
**Peripheral.** Useful only as a Peru-specific L2 regime/intervention caveat (PEN is two-state and heavily managed); contributes no direct flow-detection alpha and offers no portfolio-tradeable result.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Feasibility Verdict]]
