---
title: "Foreign Holdings of U.S. Treasuries and U.S. Treasury Yields"
authors: "Daniel O. Beltran, Maxwell Kretchmer, Jaime Marquez, Charles P. Thomas"
year: 2012
venue: "Federal Reserve Board, International Finance Discussion Papers No. 1041"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [2SLS-IV, cointegrated-VAR, Johansen, term-premium-decomposition, event-study]
alpha: [A1, A4, L1, L3, L5]
markets: [USA, JPN, CHN]
relevance: 4
pdf: "research/papers/beltran_2012_foreignholdingsyields.pdf"
tags: [gravity/lit]
---

# Beltran et al. 2012 — Foreign Holdings of U.S. Treasuries and U.S. Treasury Yields

> **One-line:** A $100B foreign-official UST inflow lowers the 5-yr term premium by **~46–50 bps in the short run** (2SLS), but only **~17–20 bps in the long run** once foreign *private* investors are allowed to react and partly offset the shock — and official flows are decisively **endogenous** (Hausman-Wu rejects exogeneity), so OLS understates the true effect.

## Citation
Beltran, D. O., Kretchmer, M., Marquez, J. & Thomas, C. P. (2012). "Foreign Holdings of U.S. Treasuries and U.S. Treasury Yields." *Board of Governors of the Federal Reserve System, International Finance Discussion Papers No. 1041*, January 2012. JEL F31, F32, F34.

## The question
Does a slowing of foreign-official purchases of U.S. Treasury notes/bonds raise long-term Treasury yields, once you properly handle (i) the two-way causation between flows and yields, (ii) unobservable forward-looking expectations embedded in long rates, (iii) the offsetting reaction of foreign private investors, and (iv) spurious-regression risk from non-stationary data? Prior work mostly assumed flows are exogenous — the paper shows they are not.

## Method & data
- **Data:** Monthly TIC, survey-/custody-consistent foreign-official (FOI) and foreign-private (FPVT) flows into long-term Treasuries, **Jan-1994–Jun-2007** (ends pre-crisis on purpose). Flows scaled by marketable Treasury notes/bonds outstanding (or GDP). Uses confidential FRBNY custody data for missing-flow adjustment (improves on Warnock-Warnock 2007).
- **Outcome = risk premia, not raw yields:** (a) the 5-yr **term premium** from the D'Amico-Kim-Wei (2010) 3-factor affine term-structure model (ex-ante, EH-component removed so it is undistorted by expected Fed policy); (b) **realized excess holding-period returns** on a 6-yr bond sold as a 5-yr a year later (ex-post, model-free). The two correlate 0.45 (t=6.36). Data first-differenced to avoid spurious regressions.
- **Short-run: 2SLS-IV.** Instruments for endogenous official flow: Japan MoF FX intervention ($547B Apr-1993–Mar-2004), Kilian (2009) exogenous oil-supply shocks, China trade+FDI BOP inflows. Strength judged by Cragg-Donald F; validity by Hansen J; endogeneity by Hausman-Wu. Newey-West HAC SEs.
- **Long-run: cointegrated VAR (Johansen FIML)** on [ΔTP, ΔFOI, ΔFPVT], lags tested 1–12 (AIC picks 4), Π rank = 1 (one cointegrating relation), normalized on the term premium.

## Key findings (with numbers)
- **OLS is wrong-signed/small:** the official-flow coefficient is positive (counterintuitive) and small — symptomatic of the simultaneity that biases naive estimates.
- **2SLS short-run (term premium):** an inflow = 1% of Treasuries outstanding lowers the 5-yr term premium by **13.5 bps**; with $2,915B outstanding (Jun-2007) that is **~46 bps per $100B**. Scaling by GDP gives −50 bps. Across valid/strong-instrument specs the range is **−46 to −50 bps**; Japan-only official inflows (instrument F=98, very strong) give a similar coefficient. Treasuries+agencies combined: 43–70 bps.
- **Endogeneity confirmed:** Hausman-Wu rejects FOI exogeneity at 5%; Cragg-Donald F=15.7 (spec 3) is borderline (just under the 19.9 Stock-Yogo 10% threshold), F=9.9 (GDP-scaled) is weaker. China and Mid-East-only instruments are weak → unreliable.
- **Realized excess returns (2SLS, medium-term):** Japan-IV coefficient 0.582–0.595, sig. 5% → a 1pp official inflow over a year lowers the end-of-year 5-yr yield ~12 bps → **$100B ≈ 42 bps** (range 39–62 bps across instrument sets). First-differenced version same sign/magnitude but loses significance → short- and medium-run elasticities are similar.
- **Long-run cointegration (the key contribution):** long-run relation **TP60 = −0.046·FOI − 0.061·FPVT** (β on FOI 0.046–0.062, all significant). A 1% holdings increase (official *or* private) lowers the term premium **5–6 bps → ~17–20 bps per $100B**. Crucially, **α3 ≈ 0**: private holdings do NOT adjust back to the long-run relation, so once private investors absorb the yield change, the net long-run official-flow impact is **dampened to ~20 bps** (from ~50 short-run).
- **Symmetry of holders:** an official-holdings decline offset by a private-holdings increase leaves the term premium ~unchanged — what matters for yields is *total* foreign holdings, not the official/private split, in the long run.
- **Vs. QE:** long-run foreign-official effects exceed Fed LSAP estimates (Gagnon 2011; D'Amico-King 2011) because foreign purchases are perceived permanent (reserves trend up) while QE was announced as temporary, and QE raised inflation uncertainty (inflation risk premium) whereas foreign buying does not.

## Mechanism
Reserve managers behave like private asset managers (BIS/Borio survey: VaR methods, external managers, mean-variance diversification) — so they respond to Treasury prices, making official flows endogenous. High investor risk aversion (VIX) drives private flight-to-safety into Treasuries, lower yields, and a stronger dollar; the stronger dollar relieves EM appreciation pressure and reduces official intervention/inflows — generating the negative VIX→FOI link and the simultaneity. The short-run price impact of an official shock is large, but price-elastic foreign private investors trade against the induced misalignment, halving the effect over the long run.

## -> Gravity application
This is the **canonical decomposition of short-run vs long-run flow→price impact**, and the empirical core for L3 sizing of the U.S. bond leg under A4/A1.
1. **L3 two-horizon transfer function:** Gravity should carry *two* coefficients per node — an **impact/short-run elasticity (~46–50 bps per $100B for U.S. 5Y)** for the immediate detected-flow trade, and a **decayed long-run elasticity (~17–20 bps)** once price-elastic offsetters react. The half-life of the price consequence is the tradable window for A1 flow-momentum; size and exit accordingly.
2. **Model the offsetter explicitly (A2/A3):** the α3≈0 finding says foreign *private* flows absorb but never mean-revert — Gravity's L1 should track the official-vs-private split and expect private flows to partially fade the official shock. The signal to fade is when private flows start chasing the official-induced misalignment.
3. **L5 identification discipline:** OLS gives the wrong sign; you *must* instrument or use endogeneity-robust methods. The negative VIX→official-flow channel is a concrete confounder to control for — any U.S. flow→yield regression in Gravity needs a risk-aversion control.
4. **Outcome choice:** trade the **term premium / excess return**, not the raw yield — the EH component is monetary-policy noise. Use a DKW-style term-premium series (or realized excess returns) as the dependent variable in L5 validation.
5. **A4 reserve-event template:** like Ahmed-Rebucci, the "1% of holdings" arithmetic converts a documented reserve-policy shift into a basis-point target for the U.S. node.

## Limitations & caveats
- Sample ends Jun-2007 — deliberately excludes the GFC, COVID, and China's *post*-2007 holdings ramp (China instruments are weak precisely because Chinese buying accelerated after the sample). The most flow-relevant era is out of sample.
- Instruments are only borderline-strong (Cragg-Donald F 9.9–15.7 in headline specs; passes 20% but not always 10% Stock-Yogo size). Japan-IV is strong but is one country.
- Residual autocorrelation persists even in first differences (Cumby-Huizinga rejects) — hence HAC SEs; some fragility.
- The authors' own prior work (Beltran et al. 2010) shows several competing studies' results are "not robust to minor specification changes" — an honest flag that this literature is unstable.
- Term-premium estimate is model-dependent (DKW affine model); excess-return measure is noisier.

## Verdict
**Core/strong-supporting** — it is the cleanest demonstration that (a) foreign-official flows are *endogenous* (so naive OLS is wrong-signed), and (b) the price impact has a large short-run value that **decays to ~20 bps long-run as price-elastic private investors offset it**. That short-run/long-run wedge is directly load-bearing for how Gravity sizes and times A1/A4 bond trades. Paired with Ahmed-Rebucci 2022 (which argues the impact is even larger once foreign yields/Fed shocks are controlled), it brackets the plausible U.S. flow→yield elasticity: ~20 bps long-run floor up to >100 bps contemporaneous ceiling.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
