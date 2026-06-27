---
title: "The Contribution of Foreign Holdings of U.S. Treasury Securities to the U.S. Long-Term Interest Rate: An Empirical Investigation of the Impact of the Zero Lower Bound"
authors: "Yixiang Zhang, Enrique Martínez García"
year: 2024
venue: "Federal Reserve Bank of Dallas, Globalization Institute Working Paper 430"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [threshold-error-correction, cointegration, FMOLS, Tobit-IV-shadow-rate, smooth-transition-regression, counterfactual]
alpha: [A4, A1, L2, L3, L5]
markets: [USA, CHN]
relevance: 4
pdf: "research/papers/bertaut_2024_foreigntreasuryholdings.pdf"
tags: [gravity/lit]
---

# Zhang & Martínez García 2024 — Foreign Treasury Holdings, the Long Rate, and the ZLB

> **One-line:** The foreign-holdings → long-rate elasticity is **regime-dependent — ~4.4 bps per 1pp of holdings pre-ZLB vs ~6.1 bps at the ZLB** — but the apparent "structural break" is *not* structural: it is the ZLB nonlinearity; replace the policy rate with a shadow rate and the break vanishes. China's holdings explain ~24 bps of the 2004-06 conundrum and kept the long rate ~25 bps higher than it would have been in 2011-14.

> **Note:** the manifest filename ("Bertaut 2024 Foreigntreasuryholdings") reflects the benchmark-consistent **Bertaut** foreign-holdings data the paper uses; the actual authors are **Zhang & Martínez García (2024)**, Dallas Fed WP 430.

## Citation
Zhang, Y. & Martínez García, E. (2024). "The Contribution of Foreign Holdings of U.S. Treasury Securities to the U.S. Long-Term Interest Rate: An Empirical Investigation of the Impact of the Zero Lower Bound." *Federal Reserve Bank of Dallas, Globalization Institute Working Paper No. 430*, September 2024. JEL C24, E43, E58, F21.

## The question
Is the (well-documented, negative) relationship between foreign official holdings of U.S. Treasuries and the 10-yr yield *stable*? Prior work found apparent structural breaks (1994 China entry, 1998 Asian crisis, 2008 GFC) and argued QE "broke" the relationship. This paper asks whether the post-2008 break is genuinely structural or merely an artifact of the **zero-lower-bound (ZLB) nonlinearity** on the short rate, which a linear error-correction model misspecifies.

## Method & data
- **Data:** Monthly **1986m01–2014m12**. Key regressor = foreign official holdings of long-term Treasury notes/bonds as a share of marketable Treasuries (net of Fed holdings), the **benchmark-consistent Bertaut–Tryon / Bertaut–Judson** series. This ratio rose 11% (1994) → 56% (end-2008), then declined. Outcome = 10-yr nominal yield. Controls: short rate, short- & long-run inflation expectations.
- **Theory:** weak-form expectations hypothesis + Fisher equation → a **5-variable cointegrating relationship** [10yr, short rate, long/short inflation exp., foreign-holdings ratio], all I(1), one cointegrating vector.
- **Baseline:** linear single-equation error-correction model (SEECM) à la Warnock-Warnock. Stability tested with Hao-Inder FMOLS-CUSUM, Hansen (1992), and Gregory-Hansen (1996) — all detect a **breakpoint at end-2008** (and Gregory-Hansen also flags 1994m02 = China's policy shift).
- **The fix — threshold SEECM:** endogenously split sample by a policy-rate threshold τ* on the 2-month moving average of the short rate → two regimes, **pre-ZLB (1986m01–2008m11) and ZLB (2008m12–2014m12)**, exactly coinciding with the ZLB.
- **The identification of cause:** replace the actual Fed Funds rate with a **shadow rate from a Tobit-IV / Heckman selection (Black 1995) model** that lets the short rate go negative. Robustness: smooth-transition regression (STR) on an ADL model; threshold VECM for endogeneity.

## Key findings (with numbers)
- **Regime-dependent long-run marginal effect:** a 1pp rise in the foreign official holdings ratio lowers the 10-yr yield by **~4.4 bps pre-ZLB vs ~6.1 bps in the ZLB regime** (cumulative dynamic multiplier; Wald test rejects equality at 5%). The *impact-period* effect is even sharper: ~5.3 bps pre-ZLB vs **~14.5 bps initial** in the ZLB regime (short-run coefficient ∆fh·dt = −0.138*** in ZLB vs −0.048 insignificant pre-ZLB).
- **The break is the ZLB, not structural:** once the **shadow Fed Funds rate** replaces the actual rate, there is **no significant break** in the foreign-holdings coefficient across regimes. So the apparent post-2008 strengthening is the ZLB nonlinearity, not a genuine regime change in foreign-demand pricing.
- **STR confirms:** transition is very fast (slope ~0.86), break ~2010m12, long-run marginal effect rises gradually ~4 bps (2008m12) → ~6 bps (2012m12) — smooth, not a jump.
- **Literature placement (their Table 1):** prior $100B-per-purchase impacts span "no effect" (Rudebusch 2006) to −61 bps (Craine-Martin 2009); Warnock-Warnock −34, Beltran −46/−50 (term premium), Bertaut 2012 −13, Kaminska-Zinna −4. International analogues: a 1pp rise in foreign share lowers sovereign yields 3–10 bps elsewhere.
- **China counterfactual 1 (conundrum):** had China's holdings grown post-2001 only at the 1994–2000 pace, the 10-yr yield would have been **~24 bps higher on average over 2004m06–2006m06** — partially explaining Greenspan's conundrum (Fed hiked 1%→5.25% over 17 FOMC meetings while the long rate stayed flat).
- **China counterfactual 2 (unwinding):** had China not started reducing holdings in 2011m07 but kept its 2001–2011 purchase pace, the 10-yr would have been **~25 bps lower on average over 2011m07–2014m12**.
- **QE counterfactual:** the three rounds of QE may have lowered the long rate by **38–55 bps on average** (the Fed's balance-sheet policy absorbed part of the rising Treasury supply, keeping the foreign-holdings ratio from falling more).

## Mechanism
Higher foreign demand pushes Treasury prices up / yields down via the term-premium channel (global savings glut / safe-asset shortage). At the ZLB, the short rate cannot fall further, so a larger share of any term-structure adjustment loads onto the long rate and the term premium — mechanically amplifying the *measured* sensitivity of the long rate to foreign holdings. The shadow-rate correction restores the missing degrees of freedom in the short rate and the elasticity becomes regime-invariant: the deep flow→price relationship is stable; only the monetary-policy environment changed.

## -> Gravity application
This is a **regime-conditioning input for L2/L3 on the U.S. bond node** under A4 (mechanical/reserve flows) and A1.
1. **L2 regime gate (the core lesson):** Gravity's flow→price elasticity for sovereign bonds is **state-dependent on the monetary regime** — at/near the ZLB (or any time short-rate space is exhausted), a given detected foreign-flow shock produces a *larger* yield move (~6 bps vs ~4 bps per 1pp here, ~14.5 bps on impact). L2 should carry a "policy-space" regime flag (use a shadow-rate gap) and scale the L3 transfer-function coefficient up when short-rate space is compressed.
2. **L5 specification discipline:** do not fit a linear flow→long-rate model across a ZLB span — it will spuriously detect a structural break and mis-size the signal. Either split by regime or use a shadow rate. This is a direct estimation rule for Gravity's U.S. validation layer.
3. **A4 reserve-event template (China):** the conundrum/unwinding counterfactuals give a concrete, monthly-resolution map from a *change in China's holdings path* to a *basis-point yield deviation* (~24-25 bps for a multi-year pace change). Combined with Ahmed-Rebucci's per-$100B impact and Beltran's short/long split, Gravity now has three independent anchors for the China-de-dollarization scenario.
4. **Detect-don't-forecast:** the cointegration framing says foreign holdings, the short rate, and inflation expectations move together in a long-run equilibrium — trade *deviations* from that equilibrium (the error-correction term has predictive power for future Δ-long-rate), not a forecast of holdings.

## Limitations & caveats
- Sample ends 2014m12 — predates the 2015+ China unwinding, 2018-19 hiking cycle, COVID, and the 2022-23 inflation/QT regime. The most recent flow dynamics are out of sample.
- Marginal effects are modest (4–6 bps per 1pp holdings) — much smaller than Ahmed-Rebucci's contemporaneous SVAR (>100 bps per $100B); this is a *holdings-ratio* (stock, slow-moving) elasticity, not a monthly-flow-shock impact, so the two are not directly comparable and Gravity must keep the units straight.
- Counterfactuals rely on linear extrapolation of China's holdings path (OLS time-trend slopes) — "everything else equal" partial-equilibrium reasoning that ignores Fed/private offset.
- Single-equation SEECM treats foreign holdings as weakly exogenous in the headline spec; endogeneity addressed only in a threshold-VECM robustness check.
- Shadow-rate is model-derived (Tobit-IV/Black 1995) — sensitive to the policy-rule specification.

## Verdict
**Supporting (strong)** — not the headline elasticity paper, but the decisive evidence that the U.S. flow→long-rate relationship is **stable in levels but regime-amplified by the ZLB**. Its load-bearing contribution to Gravity is the L2 conditioning rule: scale the bond-leg flow-impact coefficient up when monetary policy space is exhausted, and never fit a single linear flow→yield model across a ZLB regime. The China counterfactuals add a third independent anchor (≈24-25 bps for a sustained holdings-path shift) for the reserve-rebalancing scenario that Ahmed-Rebucci and Beltran also quantify.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
