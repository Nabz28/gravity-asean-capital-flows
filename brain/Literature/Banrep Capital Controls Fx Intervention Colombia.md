---
title: "Capital controls and foreign exchange market intervention in Colombia"
authors: "José Darío Uribe"
year: 2005
venue: "BIS Papers No 23 — 'Globalisation and monetary policy in emerging markets' (pp. 128-140)"
type: literature-note
category: "Country Microstructure Index"
methods: [narrative-policy-case-study, option-auction-mechanism, event-study, literature-review]
alpha: [A5, L2, L4]
markets: [COL]
relevance: 3
pdf: "research/papers/banrep_capital-controls-fx-intervention-colombia.pdf"
tags: [gravity/lit]
---

# Uribe 2005 — Colombia Capital Controls & FX Intervention

> **One-line:** Colombia's URR (unremunerated reserve requirement, set at 47% of debt ≤18m in Sep-1993) lengthened external-debt maturity but did NOT cut inflow volume or crisis vulnerability; option-based FX intervention accumulated ~$1.4bn reserves working "primarily through the signalling effect" since fully sterilised intervention had no lasting level impact.

## Citation
Uribe, J. D. (2005). "Capital controls and foreign exchange market intervention in Colombia." In *Globalisation and monetary policy in emerging markets*, BIS Papers No 23, pp. 128-140. Bank for International Settlements. (Paper written Nov-2003.)

> NOTE ON THE FILE: the manifest filename (`banrep_capital-controls-fx-intervention-colombia.pdf`) is a 289-page scan of the FULL BIS Papers No 23 conference volume (May 2005, 20+ country chapters). The relevant Colombia content is the single Uribe chapter at PDF pages 136-148 (print pp. 128-140). This note covers only that chapter.

## The question
Two questions about Colombia's 1990-2003 capital-account experience: (1) Did the price-based capital-account regulation (the URR / non-remunerated deposit imposed Sep-1993, Chile-style) improve external-debt structure and reduce vulnerability? (2) How effective was Banco de la República's post-1999 free-float FX intervention machinery (an option-based auction system) at managing the COP without compromising the inflation target?

## Method & data
- Narrative policy case study + review of prior Colombian econometric studies; annual capital-flow data 1990-2003 (Table 1: full BoP decomposition in USD millions), private external-debt term-structure tables, and the central bank's own intervention ledger (Table 3, Nov-1999 to Jul-2003).
- The FX-intervention design is described mechanically: four option types. Put/call options to accumulate/sell reserves are exercisable only when the representative market rate (TRM) is below/above its 20-working-day moving average; strike = TRM of exercise day; Dutch auction on premia. Volatility put/call options auction automatically when TRM is ≥4% from its 20-day MA (amount fixed at $180m).
- Evidence on the URR is drawn from Ocampo-Tovar (1999), Cárdenas-Barrera (1997), Rincón (1999), Villar-Rincón (2000) — the paper synthesises rather than re-estimates.

## Key findings (with numbers)
- **URR did lengthen maturity, not cut volume.** Initial deposit = 47% of debt value for maturities ≤18 months; minimum-maturity threshold extended to 3y (early 1994) then 5y (Aug 1994); single rate from May-1997, cut to **zero by May-2000**. In 1990-93 ~55% of private external debt was short-term; in 1994-98 the medium/long-to-short ratio rose to ~4:1; debt re-shortened 1999-2003. All cited studies agree the URR lengthened the maturity structure.
- **Volume effect ambiguous / contested.** Cárdenas-Barrera (1997) found the URR ineffective at reducing flows; Ocampo-Tovar (1999) (correctly starting the sample in 1993) found it effective via higher short-debt cost + imperfect substitution; Villar-Rincón (2000) flagged simultaneity (controls raise domestic rates, which pull in flows) → total volume effect "ambiguous." Uribe concludes the URR "did NOT reduce Colombia's vulnerability to the effects of a 'sudden stop'" in 1998-99 despite low short-term debt.
- **URR side-costs:** broadened bank intermediation margins (unwarranted protection of domestic financial system), supported the 1993-97 fiscal expansion, raised hedging costs and hindered FX-derivatives-market development.
- **FX intervention (option-based):** accumulated ~**$1.4 billion** in reserves via put options (Nov-1999 → 2003; accumulated put auction amount $2,929.7m, exercises $1,399.3m). Call options to sell reserves: $599.9m offered Mar-May 2003, $344.6m exercised — the COP stabilised "immediately after the announcement" in Feb-2003 when annual depreciation had exceeded 25%. Volatility call options triggered 3 times (Jul/Aug/Oct 2002, $180m each, $414m total exercised); TRM never deviated >4.3% from its MA.
- **Mechanism verdict:** intervention was "completely sterilised. Therefore it was probably successful because of its signalling effects." Selling a limited amount of reserves "does not seem to have a significant or lasting impact on exchange rate dynamics" — the *threat* of massive intervention plus the accompanying 100bp+ policy-rate hikes were the crucial success factors.

## Mechanism
Two channels. (1) Price-based capital control = a tax on short maturities → shifts the *composition* of the debt stock toward longer tenors via imperfect substitution, but the equilibrium *volume* response is muddied because the control itself raises domestic rates (a pull factor). (2) Sterilised FX intervention has near-zero portfolio-balance effect on a liquid float; its bite is the *signal* — a rule-based, transparent option auction conditioned on a 20-day-MA deviation tells the market the central bank's reaction function and coordinates expectations, especially when backed by a credible reserve buffer and aligned policy-rate moves.

## -> Gravity application
- **L2 regime-detector / A5 risk-switch:** This is a *rules-of-the-game* dossier for Colombia (COL), not an alpha signal. The single most exploitable artifact is the explicit, mechanical, public FX-intervention trigger: BanRep options activate when **USDCOP (TRM) deviates ≥4% from its 20-day moving average**. Gravity can hard-code a COL state variable "near-intervention-threshold" = |spot − 20d MA| / 20d MA approaching 4%, flagging that detected outflow-driven COP depreciation is about to meet a state actor that fades the move. That is a regime flag (do NOT chase the last leg of a COP selloff into the intervention wall) and a mean-reversion tilt once volatility options fire.
- **L4 execution caveat:** the historical 47% URR (now dormant at zero "but the mechanism remained available for future use") is a tail-risk switch — if reactivated it taxes short-tenor inflows, which would mechanically alter the price-consequence of detected flow. Keep a COL "capital-control-on" indicator in the dossier.
- Net: feeds the **Country Dossiers** layer for COL — a constraint map on how detected flows get absorbed/resisted, sharpening the conditional sizing of any COL FX/bond signal rather than generating its own edge.

## Limitations & caveats
- Written Nov-2003; the URR was already at zero (May-2000). The whole episode predates the 2014 GBI-EM rebalancing that actually opened TES to large foreign flows (see Perez-Villalobos 2021). The intervention-rule *parameters* (4% deviation, 20-day MA, $180m) are dated and have since changed.
- No formal causal identification by Uribe himself — he relies on a contested prior literature; the volume-effect of the URR is explicitly admitted to be unsettled.
- Tables 3/4 are descriptive ledgers, not regression output; "signalling" is inferred from Graph 2 co-movement, not estimated.
- Sample is small-N annual; the "sudden stop" conclusion is essentially a single 1998-99 observation.

## Verdict
**Peripheral-to-supporting.** No tradable alpha and the data is two decades stale, but it earns its place as a **COL country dossier**: it pins down the one durable, mechanical fact Gravity can use — the central bank's 20-day-MA / 4%-deviation FX-intervention trigger as a regime wall — plus the dormant-URR tail switch. Relevance 3.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
