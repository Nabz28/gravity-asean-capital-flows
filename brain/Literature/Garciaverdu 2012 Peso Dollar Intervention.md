---
title: "On central bank interventions in the Mexican peso/dollar foreign exchange market"
authors: "Santiago García-Verdú, Miguel Zerecero"
year: 2012
venue: "Bank of Mexico / BIS CCA Research Working Group on FX Market Operations (this draft March 2013)"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, FX-microstructure, intraday-bid-ask, GMM, news-surprise-dummies]
alpha: [A5, L2, L4]
markets: [MEX]
relevance: 3
pdf: "research/papers/garciaverdu_2012_peso_dollar_intervention.pdf"
tags: [gravity/lit]
---

# García-Verdú & Zerecero 2012 — Banxico Peso/Dollar FX Interventions

> **One-line:** Using a Dominguez-style intraday event study on the 5-min peso/USD bid-ask spread, the *rules-based, minimum-price* liquidity auction (Type 3, Oct-2008) shows **no robust effect** once VIX is controlled, while the *no-minimum-price* orderly-conditions auction (Type 4, Mar–Sep-2009) **robustly cut the spread by ≈−1.2×10⁻³, ≈6.7% of the average spread** — i.e. *how* an intervention is designed, not just that it happens, determines whether it moves market liquidity.

## Citation
García-Verdú, S. & Zerecero, M. (2013). "On central bank interventions in the Mexican peso/dollar foreign exchange market." *Bank of Mexico; Individual Country Paper for the BIS CCA Research Working Group on FX Market Operations*, first draft April 2012, this draft March 2013. JEL E5, F31.

## The question
Were two specific Banxico FX interventions during the 2008–09 crisis **effective** at their stated aims — (i) providing USD liquidity (Type 3) and (ii) promoting orderly conditions (Type 4) — as measured by their effect on the intraday peso/USD **bid-ask spread** (the liquidity / orderliness yardstick)? All interventions studied are **sterilised**, so any effect must run through portfolio-balance or signalling channels, not the monetary base.

## Method & data
- **Approach:** Event-study **FX microstructure** à la Dominguez (2003, 2006). Dependent variable = the **5-minute bid-ask spread** of the peso/USD. A ±20-minute window (in 5-min steps, m=−20…+20) is built around each intervention/event; coefficients β_m are *relative to intervention time*, not clock time. Estimated by **GMM** (just-identified, identity weighting; HAC with 3-lag autocorrelation).
- **Identification = a hand-built control sample** of the *most similar non-intervention days* (the 152 days when other intervention types — Type 4/5/6/7 — were active provide the comparison set for Type 3), plus controls for **12 U.S. macro announcement surprises** (Consumer Confidence, CPI, Durable Goods, Housing, IP, PPI, NAPM, Retail Sales, GDP, Unemployment, Trade Balance, Fed Funds) constructed both as surprise dummies and as standardised (size-of-shock) variables, and the lagged **VIX** as a macro-uncertainty control.
- **The two events:**
  - **Type 3 (dollar auction with minimum price):** triggered when the peso depreciated >2% day-on-day; began Oct-2008; **by far the largest by amount tendered — USD 351,058mn (>75% of all tendered dollars)**, 1,188 auctions.
  - **Type 4 (dollar auction without minimum price / no trigger):** convened *every* working day; **9 Mar–30 Sep 2009; USD 10,250mn tendered**, daily max later cut from USD 100mn→50mn (Jun-2009).
- **Econometric concerns flagged honestly:** simultaneity (the >2% trigger correlates the spread with the intervention) and endogeneity (Type 4 was itself a response to disorderly conditions).

## Key findings (with numbers)
- **Type 3 (the big one): NOT robust.** Basic specifications give significantly *positive* spread coefficients, **but these vanish once VIX is added as a control** — the apparent effect was just the post-Lehman period having a mechanically wider spread than the control sample. Conclusion: no robust evidence that the liquidity auction moved (or perversely widened) the spread.
- **Type 4: robustly NEGATIVE (effective).** Average effect **≈ −1.2×10⁻³** on the spread; against an average study-sample spread of **1.8×10⁻³**, that is a **≈6.66% reduction**, and it **survives VIX as a control** ("robust" across specifications).
- **Macro-announcement effect dominates in magnitude:** the partial sum across all 12 surprises is much larger than any single intervention coefficient; per-indicator it is roughly the *same* size as an intervention coefficient. The one robust announcement result: **at the moment of a macro surprise the spread is significantly larger (~2.5×10⁻⁴ per surprise, ≈7.2% of the intervention-day average spread)** — and most individual announcement coefficients lose significance after controlling for VIX.
- **Net:** intervention *design* matters — the flexible, continuous, no-minimum-price, interactive auction (Type 4) reliably improved liquidity; the triggered minimum-price auction (Type 3) did not robustly.

## Mechanism
Sterilised intervention can only work via (a) **portfolio balance** — Banxico sells USD / buys domestic bonds, shifting relative bond supplies when domestic and foreign bonds are imperfect substitutes (assumed reasonable for MX/US) — or (b) **expectations/signalling**, which is weak here precisely *because* the interventions are rules-based and pre-announced. The Type 4 design works on the spread because it supplies USD continuously and interactively (participants see the marginal price and re-bid), directly relieving the dealer inventory/illiquidity that widens spreads; the Type 3 trigger fires exactly when stress (and spreads) are already extreme, confounding its measured effect.

## -> Gravity application
A **microstructure-level guide to reading and trading around the policy reaction function** on the Mexico FX node — primarily an L2 regime/constraint input and an A5 risk-switch refinement, *not* a flow-detection signal.
1. **L2 regime-detector — encode Banxico's reaction function as a state boundary.** The Type 3 trigger ("peso depreciates >2% day-on-day ⇒ USD auction convened") is a *known, mechanical* policy rule. Gravity should hard-code this trigger: when detected peso outflow pushes the spot toward the −2% threshold, the probability of a stabilising USD auction jumps — bounding the downside and changing the payoff of any A1 short-peso/flow-momentum trade. Detect-the-flow still holds, but the *price consequence* is capped by the policy backstop.
2. **A5 carry+risk-switch — credit the orderly-conditions backstop.** The robust Type 4 result (spread cut ~6.7%, VIX-robust) says a continuous USD-supply program *durably* improves peso liquidity. When such a program is live, A5 can hold peso carry with a smaller liquidity-risk haircut; when it is withdrawn (the Jun-2009 daily-max cut, the Oct-2009 suspension), flip defensive.
3. **L4 execution — VIX is the dominant confounder, and the bid-ask spread is the tradable liquidity state.** The paper's central methodological lesson: *every* intervention/event effect on peso liquidity collapses or survives depending on whether VIX is controlled. Gravity's L4/L5 on the MEX FX leg must carry a global-risk (VIX) control before attributing any spread move to a detected flow.
4. **News-surprise gating.** U.S. macro surprises widen the peso spread as much as interventions do (~7% of average spread at the announcement instant). A1/A4 execution on USD/MXN should *blackout or widen stops* around the 12 scheduled U.S. releases — the spread, hence slippage, is mechanically worse there.
5. **Design > existence.** Don't model "intervention = stabilisation"; model the *type*. Only the flexible, continuous, no-trigger program robustly moved liquidity — a template for distinguishing toothless vs. binding policy across all Gravity country nodes.

## Limitations & caveats
- **Liquidity-only outcome:** the spread measures liquidity/orderliness, **not** the exchange-rate *level* — the paper deliberately does not test whether interventions moved the peso itself, so it does not directly price the trade Gravity most wants.
- **Simultaneity & endogeneity acknowledged but not fully solved** (the >2% trigger; Type 4 as a stress response). The proposed response-function fix is only sketched.
- **Crisis-window, two events, sterilised only** — external validity to calm regimes or to unsterilised/discretionary interventions is limited; the discretionary Type 7 data are not even public.
- Control sample is necessarily imperfect ("a similar day would probably itself trigger an auction"); results hinge on that construction.
- No Mexican macro controls used (only U.S. macro), by design — a known omission the authors flag for future work.

## Verdict
**Peripheral-to-supporting** — it does not detect flows or trade returns, so it sits outside Gravity's core engine, but it is a precise, credible map of the **Banxico FX-policy reaction function and the microstructure backstop** on a key node. Its value is as an **L2 constraint / A5 risk-switch input**: the −2%-trigger rule bounds peso downside, the orderly-conditions program durably tightens the spread (≈6.7%, VIX-robust), and **VIX is the indispensable control**. Useful glued to the Banxico risk-premium and intraday-volatility country notes for a full MEX FX-microstructure picture.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
