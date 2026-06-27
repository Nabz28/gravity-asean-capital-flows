---
title: "Capital Flow Waves—or Ripples? Extreme Capital Flow Movements Since the Crisis"
authors: "Kristin J. Forbes, Francis E. Warnock"
year: 2021
venue: "Journal of International Money and Finance (NBER WP 26851, 2020)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [event-identification, cloglog-panel, subsample-comparison, shadow-rate]
alpha: [A1, A3, L1, L2, L5]
markets: [global]
relevance: 4
pdf: "research/papers/forbeswarnock_2021_wavesorripples.pdf"
tags: [gravity/lit]
---

# Forbes & Warnock 2021 — Waves or Ripples? (Extreme Flows Since the Crisis)

> **One-line:** Post-GFC, the surge/stop/flight/retrenchment episodes became smaller "ripples" not "waves," and crucially **global risk (VXO) and global growth lost their significance entirely as drivers in the 2010–2018 window** — the VIX→flow link the whole literature relied on has weakened.

## Citation
Forbes, K. J. & Warnock, F. E. (2021). "Capital Flow Waves—or Ripples? Extreme Capital Flow Movements Since the Crisis." *Journal of International Money and Finance* (NBER Working Paper No. 26851, March 2020).

## The question
Has the incidence and — more importantly — the *drivers* of extreme capital flow episodes (surge/stop/flight/retrenchment) changed since the GFC? In particular: did unconventional AE monetary policy drive bigger surges/stops, and does global risk still predict episodes the way it did in Forbes-Warnock (2012)?

## Method & data
Direct extension of FW2012: updates the gross-flow dataset to **BPM6 standard, 58 countries, 1980q1–2018q4** (episodes from 1985q4, needing 24 quarters of history). Same four episode types via the same ±2-SD-over-trailing-5yr rule. Same cloglog panel of Prob(episode) on lagged global (VXO risk, global M2 liquidity, global long rate, global growth), regional contagion, and (later) domestic growth. Key design move: **three sub-windows** — full (1985–2018), pre-crisis (2000–2007), and **post-crisis (2010–2018, only 32 quarters/country)** — to test for changed drivers. "New baseline" (Table 4) swaps the policy-rate variable for **Krippner shadow short rates** (US/EA/JP/UK avg, to capture QE/forward guidance) and adds **oil-price changes**. Also classifies episodes as debt- vs equity-led and portfolio- vs bank-led.

## Key findings (with numbers)
- **Incidence DID NOT rise post-GFC — it fell.** Largest post-2009 "ripple" was 2015 (first Fed hike in a decade): 24% of countries had a stop, 22% retrenchment — vs pre-crisis peaks of 32%/33% and 2008-09 peaks of **79%/64%**. For EMEs in 2015: 43% had a stop (vs 79% GFC peak, 31% pre-crisis peak).
- **Full-sample (1985–2018) results match FW2012:** global risk and global growth still drive all four episode types (low risk + strong growth → surges/flight; high risk + weak growth → stops/retrenchment). Global liquidity (M2) still insignificant — replicates the original.
- **The post-crisis (2010–2018) regression is the headline:** **global risk and global growth are NO LONGER significantly correlated with ANY of the four episode types.** Regional contagion weakens (only ~half the coefficients significant, and only at 10%). Robust across alternative risk measures (VXO changes, Variance Risk Premium), shadow vs level rates, commodity vs oil prices, 2011 start.
- **Global interest rate sign-flip:** in the naïve full update, global long rates turn positive-and-significant for all episodes (counterintuitive); the authors attribute this to omitted-variable bias (unconventional policy + commodities), motivating the shadow-rate + oil-price respecification.
- **Oil prices emerge as the most-often-significant post-crisis variable:** higher oil → fewer stops/retrenchments.
- **Domestic growth matters at the margin:** countries with a growth pickup → more surges, fewer stops (full/pre-crisis); post-crisis only surges remain. But "ripples since the GFC are difficult to explain" with global+contagion+local variables.
- Vast majority of all four episode types are **debt-led** (large debt-flow changes, not equity).

## Mechanism
The proposed mechanism for the weakened VIX→flow link: tighter prudential/macroprudential regulation shrank cross-border **bank flows** (the most volatile, most VIX-correlated type), so aggregate flow sensitivity to global risk fell. With bank flows muted, the global financial cycle transmits less through capital flows. Episodes are now driven by more idiosyncratic, country/commodity-specific factors.

## -> Gravity application
Tightens the design constraint from FW2012 and converges with Cerutti. Concretely: (1) **L2 regime-detector must be adaptive, not static.** A VIX-only regime gate that worked pre-2008 *stopped working* in 2010–2018. Gravity cannot hardcode "VIX up = stop regime"; it must re-estimate the risk→episode mapping on a rolling window and down-weight VIX when its predictive content decays. (2) **Reinforces detect-don't-forecast:** if even *ex-post* drivers can't explain post-crisis ripples, *ex-ante* forecasting is hopeless — L1 must detect the realized episode (the ±2SD rule still works fine) and L3/L4 trade its price consequence. (3) **Add commodity/oil and the USD as regime inputs** — oil is now the most reliable post-crisis correlate; per the cited Bertaut/Burcu work, USD has displaced VIX as the global-cycle proxy. Gravity's L2 should carry oil and the broad dollar alongside (decayed) VIX. (4) **Debt-led episodes** → the flow sensor should weight portfolio-debt and bank gross flows most heavily, as that is where the episodes live. (5) The 2015 Fed-liftoff ripple (24%/43% stops) is a clean **A3/A4 event** — a single AE policy date propagating cross-sectionally — exactly the kind of mechanical spillover Gravity targets.

## Limitations & caveats
- **Post-crisis sample is tiny: 32 quarters/country.** The authors repeatedly stress you cannot tell whether drivers truly changed or whether power is just too low. The "VIX no longer matters" result is suggestive, not definitive.
- Still quarterly, still low pseudo-R²; predicts episode incidence, not magnitude or returns.
- Correlational, no causation.
- BPM5→BPM6 transition + manual gap-filling introduces data-construction noise; some early-episode dates shift vs FW2012.
- Shadow-rate and oil additions are partial fixes for omitted-variable bias, not a structural model.

## Verdict
**Core (as a pair with FW2012 and Cerutti)** — it is the time-update that proves Gravity's regime layer cannot be static. The taxonomy and detection rule survive; the *driver stability* does not. This is the empirical mandate for an adaptive, rolling-re-estimated L2 that demotes VIX, promotes USD/oil, and never assumes a fixed push-factor map. Slightly lower standalone relevance than FW2012 only because it inherits that paper's machinery rather than introducing it.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
