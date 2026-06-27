---
title: "Why Do Demand Curves for Stocks Slope Down?"
authors: "Antti Petajisto"
year: 2009
venue: "Journal of Financial and Quantitative Analysis, Vol. 44, No. 5 (Oct 2009), pp. 1013–1044"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [equilibrium-model, CAPM-calibration, delegated-management, comparative-statics, event-study-evidence]
alpha: [A4, A2, L1, L4]
markets: [USA]
relevance: 3
pdf: "research/papers/httpswww.petajisto.netpaperspetajisto20200920jfqa20-20demand20curves.pdf"
tags: [gravity/lit]
---

# Petajisto 2009 — Why Do Demand Curves for Stocks Slope Down?

> **One-line:** A representative-agent CAPM says a 10% uninformed supply shock should move a stock **only ~0.11 bp** — yet S&P 500 index changes move prices **~3.7–12.3%**; Petajisto resolves the puzzle by **delegation to active managers**, calibrating that a realistic **1.5% management fee** makes the same 10% shock move price **0.60% (1-yr) / ~3% (5-yr, ≈¼ of the actual index premium)** — **>500× the CAPM** — i.e. institutions, not household risk aversion, set cross-sectional demand elasticity.

## Citation
Petajisto, A. (2009). "Why Do Demand Curves for Stocks Slope Down?" *Journal of Financial and Quantitative Analysis* 44(5), 1013–1044. doi:10.1017/S0022109009990317. (Revised from his 2003 MIT Sloan dissertation chapter.)

## The question
Empirically, **uninformed supply shocks move stock prices** (the cleanest case: S&P 500 index additions/deletions with no cash-flow news), implying **downward-sloping demand curves**. But neoclassical asset pricing (CAPM/APT) says demand curves should be **essentially horizontal** — price = discounted cash flows, so supply shouldn't matter. The gap is *several orders of magnitude*. **What equilibrium structure makes demand curves realistically steep** without abandoning a plausible market risk premium?

## Method & data
- **Benchmark CAPM calibration:** N_S=1,000 stocks, 1-unit supply each; representative CARA investor, risk aversion γ=1.25×10⁻⁵ calibrated to a **5% market risk premium, 20% market vol, 30% idiosyncratic vol**, price ≈100. Compute the price impact of a **−10% supply shock** (≈ an S&P 500 addition).
- **The puzzle quantified:** with the rep agent holding the whole market, a 10% shock is only **1/10,000 of his portfolio** → he demands a trivial premium → price barely moves. (Separately: even a perceived **+1% idiosyncratic alpha** would, in CAPM, make him pour **~$1tn** — 3× GE's cap — into one stock. Absurd → no single-rep-agent model can match both a realistic risk premium and realistic stock-level demand curves.)
- **The model:** insert a layer of **delegated active managers**. End investors (CARA) can only access individual stocks via an **active manager (stock picker)** or a **passive market-portfolio manager**; active management costs a **fixed cost paid as a proportional fee f**; exogenous **noise traders** hold a random portfolio (creating the active opportunity). Solve for the equilibrium fee, active capital, alpha dispersion, and demand-curve slope.
- **Key equilibrium condition:** end investors must be **indifferent** between active (positive before-fee alpha, charges fee) and passive (zero alpha, zero fee) → **before-fee active alpha ≈ the fee** → equilibrium **alpha dispersion across stocks** must be wide enough to generate that portfolio alpha. The active manager's **effective risk aversion γ̂ ≈ γ_e + (linear in f)** — approximately linear in the fee.

## Key findings (with numbers)
- **CAPM benchmark:** a −10% supply shock raises price **0.16 bp** (≈0.11 bp relative to other stocks) — the "almost perfectly horizontal" demand curve.
- **With delegation (Table 1, 1-yr horizon):** price impact of a −10% shock rises sharply with the fee — fee 0% → 0.0011%; **0.5% → 0.20%; 1.0% → 0.40%; 1.5% → 0.60%; 2.0% → 0.80%.** A **realistic 1.5% fee ⇒ 0.60% impact**, which is **>500× the zero-fee CAPM case.** Even a tiny **0.1% fee raises effective risk aversion ~40×**, making end-investor risk aversion **irrelevant** to cross-sectional pricing.
- **Horizon matters (5-yr, Table 1B):** if mispricings correct over 5 years (half-life ~2.5y), impacts scale up ~5×: **1.5% fee ⇒ ~2.9%; 1.0% ⇒ 2.0%** — a −10% shock then moves price **~3%, ≈ one-quarter of the actual S&P 500 index premium.** Equilibrium per-stock alpha dispersion at f=1.5% is **±1.2% (1-yr)** / **−5.4% to +6.0% cumulative (5-yr)**.
- **Empirical anchors it explains:** the **July 2002** S&P 500 swap of 7 non-US firms — deletions **−3.7%**, additions **+5.9%** next day; over 10 days **−6.6% / +12.3%**, **no reversal** in 2 months. Typical S&P 500 add/delete impact **~10%** in that era. Block-trade/SEO elasticity estimates (median −4.31, mean −11.1; Loderer et al. 1991) corroborate steep curves.

## Mechanism
**Decouple two pricing roles.** The *market portfolio* is still priced by end investors' collective risk aversion (5% premium). But the *cross-section* of individual stocks is priced **separately by active managers**, whose risk-bearing capacity is set by **how much capital end investors delegate**, which in turn is pinned by the **fee**. Because active capital is finite and constrained to be fully invested, an uninformed supply shock to one stock **cannot be costlessly arbitraged** — the limited active capital demands compensation, so price moves materially. Institutions thus *minimize* (not create) the distortion from the underlying fixed cost, but they leave demand curves **far steeper than CAPM**.

## -> Gravity application
This is the **micro-foundation for downward-sloping demand**, the assumption underneath every Gravity flow→price trade — supporting theory, US-equity-specific.
1. **Theoretical licence for A4/A2 (why mechanical flow moves price).** Petajisto proves *structurally* that uninformed flow moves prices because **finite delegated active capital** sets the elasticity. Gravity's claim that a detected (uninformed) cross-border flow has a tradable price consequence rests exactly on this; cite as the demand-curve foundation alongside Gabaix-Koijen inelastic-markets.
2. **Elasticity is set by *active capital available to absorb*, not by total AUM.** The sizing lesson: the price consequence of a flow depends on **how much unconstrained active/arbitrage capital stands ready**, not the gross size of the forced flow. For Gravity this means the **same EM flow has a bigger consequence when local arbitrage capital is thin** — couples directly to L2 (intermediary-capacity regime) and to position sizing in L4.
3. **Horizon amplification.** The 1-yr→5-yr scaling (0.6%→3%) says **slow-correcting mispricings capitalize into much larger price moves today**. Gravity's holding-period choice matters: if a flow-induced mispricing reverts slowly, the *initial* displacement is large and the trade can be held; if it reverts fast (cf. Harvey et al. 2-week rebalancing reversion), it's a short-horizon play.
4. **No-reversal evidence (July 2002).** Index-change impacts that **persist** (no 2-month reversal) tell Gravity that *some* mechanical-flow consequences are durable repricings, not just transient pressure — distinguishing held A4 positions from fast-revert A1 reversal trades.

## Limitations & caveats
- **Theory + calibration, US equities** — no panel estimation, no out-of-sample test, no FX/bonds, no cross-border content. Gravity uses it for *mechanism*, not coefficients to trade on.
- **2009 vintage; pre-passive-dominance.** The fee/active-capital calibration predates the passive surge — and Greenwood-Sammon (2022) show the *index effect it explains has since collapsed to zero*. So the magnitudes are **historical**; the *mechanism* (finite active capital → steep curves) endures, the *level* does not.
- Stylized (homogeneous stocks, exogenous noise traders, no agency frictions, fixed cost = pure information cost) — a clean existence proof, not a calibrated demand system.
- Calibration is sensitive to the **assumed correction horizon** (1 vs 5 yr swings impact 5×), which is not estimated.

## Verdict
**Supporting (micro-foundation)** — the canonical theoretical answer to *why* uninformed flow moves prices (finite delegated active capital, not household risk aversion), with a clean calibration (1.5% fee ⇒ 0.6%/3% impact, >500× CAPM) that licenses Gravity's flow→price premise and sharpens the sizing intuition (consequence ∝ thinness of arbitrage capital). Peripheral as a source of tradable magnitudes (US-equity, pre-passive, and the very effect it explains has since decayed — see Greenwood-Sammon). Cite for mechanism under the Alpha Engine, not for calibration.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
