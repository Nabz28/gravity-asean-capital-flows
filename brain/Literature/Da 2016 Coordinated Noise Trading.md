---
title: "Coordinated Noise Trading: Evidence from Pension Fund Reallocations"
authors: "Zhi Da, Borja Larrain, Clemens Sialm, José Tessada"
year: 2016
venue: "NBER Working Paper No. 22161 (later Review of Financial Studies)"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [event-study, panel-regression, placebo-test, Local-Projection-style-event-window, demand-elasticity]
alpha: [A1, A4, L1, L3]
markets: [CHL]
relevance: 5
pdf: "research/papers/da_2016_coordinated_noise_trading.pdf"
tags: [gravity/lit]
---

# Da, Larrain, Sialm & Tessada 2016 — Coordinated Noise Trading (Chile pension switches)
> **One-line:** A US$20/yr advisory ("Felices y Forrados") coordinated Chilean pension savers into A↔E fund switches of US$1–5bn (10–20% of fund assets) that forced AFPs to trade ~$395m of equity vs $205m daily market turnover, producing a clean, predictable +1.06% first-day equity price-pressure shock (demand elasticity −0.45) that fully reverts within ~2 weeks — a directly tradable, flow-induced, mean-reverting signal.

## Citation
Da, Z., Larrain, B., Sialm, C. & Tessada, J. (2016). "Coordinated Noise Trading: Evidence from Pension Fund Reallocations." NBER WP 22161.

## The question
Can noise traders move asset prices when markets are dominated by institutional investors? Chile's free-switching DC pension system + a popular market-timing advisory provides a near-experimental setting: do coordinated, fundamentally-uninformed reallocation recommendations create aggregate price pressure, and how large/persistent?

## Method & data
- Event study of the first 15 FyF recommendations (Jul-2011 to Jan-2014), all pure switches between Fund A (equity-heavy, 16.9% domestic equity) and Fund E (bond-heavy, 80.1% domestic FI). Day 0 = email (after market close).
- CAARs vs MSCI World (in CLP); sign-flipped for sell-equity recs so they aggregate. Cross-sectional panel with Flow-Induced-Pressure (FIP, à la Greenwood-Thesmar / Lou). Time-series daily regressions (Jan-2010–Feb-2014) with controls (past returns, squared returns, PE, 2y/10y yields, inflation, FX, MSCI World). Placebo dates 2003–06 via probit. Logit model of what drives recs.
- Data: Superintendencia de Pensiones (SAFP), Santiago Exchange/Economatica, LVA fixed-income indices, Central Bank, Google SVI.

## Key findings (with numbers)
- **Flows are huge and coordinated.** Switches of US$1–5bn = 10–20% of fund assets; the FyF dummy explains >27% of monthly A/E flow variation (t=3.24). Funds A and E are only US$28bn / US$14.1bn. A $2.5bn switch ⇒ ~$395m domestic-equity trade vs daily market turnover of only ~$205m (2–5× daily volume).
- **First-day equity price pressure = +1.06%** (Table 5; +105 bp in raw time-series reg, +77 bp after controls). Significant at 1% for the first couple of days, reverts completely by day 15. A +0.64% pre-announcement move (day −1) is *excluded* to avoid contamination.
- **Demand elasticity = −0.45** (Δ%q ≈ 0.48%, Δ%p = 1.06%) — *more inelastic* than US index-addition estimates (Shleifer −1; Wurgler-Zhuravskaya −5 to −11). Demand curves for stocks slope down, steeply, in this thin market.
- **It's noise, not information.** Recs follow short-term trends (logit on lagged weekly stock/bond returns; low pseudo-R²). A "tradable" strategy from the 5th rec actually *underperforms* buy-and-hold A or E. Placebo dates show no price pressure. Effect strengthens over time with FyF popularity (2nd subsample first-day effect >2× first), and is concentrated in *buy-equity* days (easier to front-run than short, given short-sale limits in Chile).
- **Cross-section:** higher-FIP stocks (over-weighted by Fund A relative to market cap) get more price pressure (sig. days 2–3) and more turnover (sig. days 1–4/5); a 1% rise in FIP raises monthly volatility 0.6–1.8%. Effect lives in the ~10 largest stocks (50–60% of mkt cap).
- **Bond market:** weaker, max −33 bp by day 11 (10% sig.), because Fund E holds a big cash buffer (16.4% vs Fund A's 2.9%).
- **AFP response:** funds raised cash and ETF holdings, cut illiquid Chilean stocks/bonds — a structural liquidity-defence with welfare cost (~10 bp/month per 10% cash shift).

## Mechanism
A coordination device (the advisory, amplified by social media — Google SVI confirms) turns dispersed retail savers into a single large, predictable, trend-following order. AFPs must execute the switch within days (≤5%/day regulatory cap, 4-day settlement), forcing concentrated trades into a thin market. Price pressure is the temporary cost of immediacy; smart liquidity providers/front-runners take the other side and earn the reversal. Pure DeLong-Shleifer-Summers-Waldmann noise-trader price pressure, surviving institutional ownership because the institutions are *agents* of the noise traders.

## -> Gravity application
- **A1 flow-momentum & A4 mechanical/index flows — top-tier signal.** This is almost the platonic Gravity trade: a *detectable, pre-announced, mechanical* flow (the FyF rec + the 2-day settlement schedule N=NA·p_t+2 ratio) with a known price consequence (+1% day-1) and known horizon (reverts ~2 weeks). Gravity's L3 should run an A4-style "mechanical flow" detector on public FyF recommendation dates and the SAFP daily-switch spike series; the trade is to take the same direction day 0–1 (momentum/price-pressure capture) OR provide liquidity for the reversal over days 5–15 (A2 mean-reversion).
- **L1 flow-sensor:** Gives a concrete, scrapable flow primitive — daily voluntary switch counts (SAFP) and monthly A↔E net flows. Spikes are near-perfectly tied to a public advisory. Replicate the FIP construction (signed fund-A flow × stock weight / mkt cap) to map aggregate flow to the cross-section.
- **L3 cross-section (A2 market-neutral):** High-FIP large caps are the price-pressure carriers; build a long/short within Chilean equities on FIP rank to harvest the pressure & the volatility premium.
- **L2 regime / liquidity:** The elasticity (−0.45) quantifies how thin the market is — Gravity should size flow-impact expectations by local demand elasticity, much steeper in small EMs than the US. The AFP cash-buffer response is a slow regime shift that *dampens* future bond-market pressure (watch fund-E cash %).
- **Cross-market read:** mirror-image A↔E flow links Chilean equity and government-bond price pressure in opposite signs — a built-in equity-vs-bond relative-value leg.

## Limitations & caveats
- Only daily aggregate switch counts are public (authors lack intraday); the cleanest A4 dates require knowing FyF rec timing, which post-2014 became fuzzier (traffic-light pre-warnings, partial A/C/E switches that dilute the signal — magnitude falls but stays significant).
- Pre-announcement leakage (+0.64% day −1) means part of the edge is gone before the public date; Gravity must source the rec fast or trade the residual.
- Highly Chile/AFP-specific institutional plumbing (free switching, 5%/day cap, 4-day settlement). The *mechanism* (coordinated retail flow → institutional forced trade → price pressure → reversal) generalizes, but the exact instrument doesn't.
- Sample is small (15 clean events); reversal timing is noisy.

## Verdict
**Core.** Among the best Gravity-relevant papers in this batch: a clean, near-causal, tradable flow→price-pressure→reversal chain in an institutionally-dominated EM, with quantified elasticity and horizon. Directly informs A1/A4 detectors, L1 flow primitives (SAFP switches), and the FIP cross-sectional construction. The standing risk is signal decay as FyF's recs became partial/pre-warned.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
