---
title: "Capital Flows, Push versus Pull Factors and the Global Financial Crisis"
authors: "Marcel Fratzscher (European Central Bank)"
year: 2012
venue: "Journal of International Economics (also ECB Working Paper No. 1364, July 2011)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [factor-model, pooled-OLS, crisis-interaction-dummies, fund-level-flows, encompassing-stepwise-selection, push-pull-decomposition]
alpha: [A1, A2, A3, A5, L1, L2]
markets: [global, USA, EUR]
relevance: 5
pdf: "research/papers/fratzscher_2012_pushpull.pdf"
tags: [gravity/lit]
---

# Fratzscher 2012 — Push vs Pull Factors in Global Capital Flows (GFC)
> **One-line:** During the 2007-08 crisis common ("push") factors drove **~73% of net portfolio flows for the median country**, but the sign of the risk channel **flipped** — higher VIX pulled capital *into* EMEs pre-crisis and *out of* EMEs during it (flight-to-safety) — and in the 2009-10 recovery domestic ("pull") factors took over.

## Citation
Fratzscher, M. (2012). "Capital Flows, Push versus Pull Factors and the Global Financial Crisis." *Journal of International Economics* 88(2): 341-356. ECB Working Paper No. 1364 (July 2011). JEL F3, F21, G11.

## The question
What drove the 2008 collapse and the 2009-10 surge in global portfolio capital flows — common global shocks ("push": Fed/AE monetary-fiscal policy, global liquidity, global risk) or country-specific characteristics ("pull": institutions, fundamentals, policies)? And critically: did the *transmission* of those shocks change during the crisis? The push-vs-pull answer carries a policy payload (does it justify capital controls?), but for Gravity the value is the decomposition machinery itself.

## Method & data
- **Data:** EPFR Global fund-level portfolio flows — >16,000 equity funds + >8,000 bond funds, ~USD 8tn AUM. Net flows = active AUM change net of valuation. Aggregated to **50 recipient countries** (mostly EMEs), **weekly**, 12 Oct 2005 – 22 Nov 2010 (~266 weekly obs). EPFR covers only 5-20% of market cap but tracks total BoP portfolio flows closely (per Jotikasthira-Lundblad-Ramadorai). US excluded as recipient (most factors are US variables). Cleaning: drop funds <$5m, drop weekly flows outside ±50% of AUM, keep only continuously-reporting funds.
- **Model:** A two-tier **factor model**. Eq (1): net flow fᵢ,t = expected flow (lagged flows + rate differentials) + βᵢ,t′·Sₜ + εᵢ,t, where Sₜ is the factor vector. Eq (2)-(3): factor loadings βᵢ,t are made functions of a crisis dummy Dₜ and country determinants Zᵢ,t, so a loading can *change during the crisis* (the J / "gamma" interaction term) and *vary across countries* by fundamentals.
- **Factors Sₜ (7):** 8 discrete crisis-event dummies; **TED spread** (liquidity); **VIX** (risk, orthogonalized on TED); composite **US macro-news shock** (Bloomberg surprise across 9 series); **domestic macro-news shock**; **US equity return**; **domestic equity return** (orthogonalized on US). Crisis window: 7 Aug 2007 – 15 Mar 2009; robustness on post-Lehman 15 Sep 2008 – 14 Mar 2009.
- **Determinants Zᵢ,t (4 groups):** external exposure (trade openness, CPIS portfolio stock, stock-mkt cap, Chinn-Ito openness); institutions/risk (ICRG, sovereign rating); macro fundamentals (CA, reserves, growth, inflation, rates, fiscal, public/short-term debt); crisis financial policies (capital injections, deposit/debt guarantees, capital controls). Estimator: pooled OLS, encompassing stepwise (drop if not sig at 20%).
- **Push-pull decomposition:** fitted flow split into push part f̂ᴳ (common factors × loadings) and pull part f̂ᴰ (expected flow + country determinants + idiosyncratic), with shares Xᴳ = f̂ᴳ/f̂ and Xᴰ = f̂ᴰ/f̂.

## Key findings (with numbers)
- **The risk-channel sign flip (the headline):** Pre-crisis, a rise in VIX → net *outflows from AEs, inflows to EMEs*. During the crisis this **reversed** — the spike in global risk drove capital *out of EMEs and into AEs*. Same sign reversal for crisis events, US macro news, and domestic macro news. This is flight-to-safety, identified directly from loading changes, not assumed.
- **Asset-class asymmetry:** Bond flows swung far more than equity flows. Lehman triggered **~30% outflow from EME bonds** (ex-valuation) over 4-5 months; EME equities only declined modestly. EME bond AUM then nearly **doubled** Mar-2009→Nov-2010. AE *bonds* received net *inflows* on crisis events (safe haven), while AE+EME equities saw outflows.
- **Push share during crisis:** Common factors accounted for **~73% of net flows for the median country** during the 2007-08 crisis — push dominant.
- **Pull takes over in recovery:** Over the full 2005-2010 span push ≈ pull (roughly 50/50), but **since 2009 domestic factors dominate**, accounting for *most* of the cumulated net flows into Emerging Asia and Latin America during the surge.
- **What explains cross-country heterogeneity:** Institutional quality, sovereign rating, and macro fundamentals strongly insulate flows — the "shock-absorber" null (J1 > 0) confirmed in **>9 of 10 cases** when allowing crisis-specific interaction. Better-rated countries had much smaller flow sensitivity to crisis events/TED/VIX.
- **External exposure is nearly irrelevant:** Trade and financial openness did *not* explain crisis flow heterogeneity — contagion ran through risk-repricing and domestic quality, not trade/finance linkages.
- **FX reserves anomaly:** High-reserve countries suffered *larger* outflows (wrong sign vs the insulation null) — because high-reserve countries are disproportionately EMEs with weaker institutions.
- **Negative cross-period correlation:** Countries most sensitive to common shocks pre-crisis had the sharpest *reversal* of those elasticities during the crisis (boxed negative correlations in Table 9). Non-crisis betas would have *over-predicted* EME outflows and *under-predicted* AE outflows — the loadings genuinely break.
- **Post-Lehman amplification:** Restricting the crisis window to post-Lehman, sensitivities to liquidity (TED) and US macro shocks are substantially *larger* — investors reacted more sharply to information in turmoil.
- **European sovereign debt 2009-10 was NOT a global push factor:** Adding euro-crisis events as a separate factor yields a coefficient on EME flows that is neither economically nor statistically significant — that crisis didn't reach globally.

## Mechanism
Global "push" shocks (a liquidity squeeze, a risk spike, a US macro surprise) are transmitted to every country, but the *loading* — how much a given country's flows respond — is governed by that country's institutional quality and fundamentals. In calm times risk-on capital chases EME yield (high VIX → EME inflows). When global risk explodes, the *price of risk* re-rates: the same VIX move now triggers a flight to AE safe assets, and the countries hit hardest are precisely the ones that received the most risk-on capital before. So push factors deliver the *impulse*; pull factors (quality, fundamentals) shape the *cross-sectional response and the sign*.

## -> Gravity application
This is the empirical backbone for Gravity's **L2 regime-detector** and the **A5 carry+risk-switch** alpha, and it disciplines the whole detect-don't-forecast philosophy.
- **L2 regime-detector — the risk-channel sign flip is the regime.** The single most actionable result: the mapping VIX→flow-direction *reverses sign* across a risk regime boundary. Gravity's L2 must detect the risk-on/risk-off regime (TED + VIX level/velocity) and *switch the sign of the expected flow-price relationship* accordingly. A flow-momentum model with a fixed sign will be wrong in exactly the high-payoff moments (Lehman-type events). Use the crisis-window definition (TED rising 5σ) as a template trigger.
- **A5 carry + risk-switch.** Pre-crisis VIX↑ → EME inflows = the carry/risk-on leg; crisis VIX↑ → EME outflows = the flight-to-safety leg. Gravity trades the *price consequence* of each leg (EM FX/equity/bond beta to risk), flipping exposure when L2 flags the regime change — never forecasting the VIX, only conditioning on its observed regime.
- **A2 cross-sectional market-neutral.** The "institutional quality / sovereign rating insulates flows" result gives a *cross-sectional pull score*: in a risk-off detection, go long the price consequence in high-quality (insulated) names and short the low-quality (high-sensitivity) names. Rating + ICRG + reserves-relative-to-quality is a ready cross-sectional ranking. (Note the FX-reserve sign caveat — don't use reserves naively.)
- **L1 flow-sensor weighting — bonds > equities for detection.** EME bond flows are far more sensitive to common shocks than equity flows, so bond-flow signals carry more information about regime stress; weight the bond-flow channel higher when sizing crisis-regime signals.
- **A3 spillover scoping.** The euro-crisis-was-not-global result warns against assuming every regional stress event propagates — Gravity's spillover graph (A3) should be *empirically gated* (only wire edges that show measured transmission), not assumed from geographic/trade proximity, since external exposure didn't explain heterogeneity here.
- **Push-pull share as a meta-signal.** The decomposition (push ≈73% in crisis, pull-dominant in recovery) tells Gravity *which engine to trust when*: in detected risk-off, lean on common-factor / beta trades (push); in calm surges, lean on country-specific carry/momentum (pull).

## Limitations & caveats
- **Short, extraordinary sample (2005-2010):** one crisis + one recovery. Push-pull literature usually spans decades; the loadings estimated here are conditional on a single regime cycle and may not generalize.
- **EPFR ≈ 5-20% of market cap:** flows are a *proxy* for total cross-border flows (the same partial-observability Gravity's sensors face). Fund domiciles are overwhelmingly in AEs, so this is mostly *AE-investor* behavior toward EMEs.
- **Decomposition is whole-sub-period:** the 73% / 50-50 figures are averaged over multi-month windows; over shorter windows the push/pull mix swings — don't treat the share as a stable parameter.
- **Factor exogeneity is imperfect:** VIX/TED/US returns could be partly endogenous to global flows; author argues small-country flows can't move US markets weekly, but it's an assumption, hence "factor" not "shock."
- **Net (not gross) flows, weekly:** misses within-fund rebalancing and intra-week dynamics; says nothing about the high-frequency price-impact kernel Gravity ultimately trades.
- **No trading test:** this is an explanatory/attribution model, not a backtested signal — the alpha is in the *regime-conditioning insight*, which Gravity must itself validate (L5).

## Verdict
**Core.** This is the canonical empirical push-pull paper and it hands Gravity its most important single mechanism: the **risk-channel sign reversal across regimes**, identified cleanly from time-varying factor loadings on real fund-level flows. It directly informs L2 (regime detection), A5 (risk-switch), and A2 (quality-based cross-sectional ranking), and its "common factors deliver impulse, country quality shapes response" structure maps one-to-one onto Gravity's layered design. Quantitatively concrete (73% push in crisis, ~30% EME-bond outflow on Lehman, >9/10 insulation tests confirmed). Held at the top of the scale despite the short sample because the *structural* lessons — regime-dependent signs, bond>equity sensitivity, exposure-irrelevance — are exactly what a flow-detection engine needs.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
