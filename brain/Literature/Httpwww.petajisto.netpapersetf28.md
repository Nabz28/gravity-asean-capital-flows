---
title: "Inefficiencies in the Pricing of Exchange-Traded Funds"
authors: "Antti Petajisto"
year: 2011
venue: "Working paper (Aug 2011 draft; published Financial Analysts Journal, 2017, 73(3))"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [cross-sectional-dispersion, panel-regression, long-short-strategy, intraday-TAQ]
alpha: [A4, A2, A3, L1, L3]
markets: [USA, global]
relevance: 4
pdf: "research/papers/httpwww.petajisto.netpapersetf28.pdf"
tags: [gravity/lit]
---

# Petajisto 2011/2017 — Inefficiencies in the Pricing of ETFs
> **One-line:** ETF prices deviate from NAV — only 14 bp on average but with 50 bp volatility (50-130 bp for international-equity ETFs whose underlying trades in a different time zone) — and the **ETF premium predicts next-day share creation (1% premium → +3.5% shares vs daily volume) and reverses within ~3 days**, making the ETF premium a real-time, observable proxy for demand pressure on the underlying basket.

## Citation
Petajisto, A. (2011, draft Aug 29 2011; published 2017). "Inefficiencies in the Pricing of Exchange-Traded Funds." *Financial Analysts Journal*, 73(3), 24-54.

## The question
ETFs have an arbitrage mechanism (authorized participants create/redeem shares for the underlying basket) that should keep price ≈ NAV. How large are the residual deviations, are they true *mispricings* vs just *stale NAV* (esp. for international/illiquid underlyings), do market makers trade against them, and can the cross-section of similar ETFs be exploited for abnormal returns?

## Method & data
- **Data:** ~982 live + 96 dead US-traded ETFs, focus **Jan-2007 to Dec-2010** (ETF market grew ~30x to ~$1tn by 2010). Six sources: CRSP (prices), Bloomberg/iShares/OpenTick (daily NAV, 97-99% of assets), Morningstar (categories/benchmarks), NYSE TAQ 5-min (intraday spreads). End-of-day price = bid-ask midpoint (per Engle-Sarkar).
- **Method (novel staleness fix):** sort ETFs into groups tracking *near-identical* indices; use the **group mean price** as a real-time proxy for true underlying value, so an ETF's dispersion *around its group mean* is mispricing not staleness — no assumption about underlying price dynamics needed. Panel regressions (double-clustered SEs on fund and time) of share creations on lagged premium and premium on creations. Long-short trading strategy on cross-sectional premium dispersion; Carhart four-factor alpha.

## Key findings (with numbers)
- **Average premium ≈ 14 bp** (ETFs not systematically over/under-priced, unlike closed-end funds at −10-20%), but **volatility ≈ 50 bp** (95% band roughly ±100 bp). By class: diversified US equity & US govt bonds **10-20 bp** vol; **international equities 50-130 bp**; illiquid US munis/corporates/high-yield **50-160 bp** (up to 157 bp → ±6% band); even liquid US *sector* funds 30-70 bp (not explainable by staleness).
- **Not transaction costs / not just staleness:** minimizing premium within the bid-ask spread cuts VW vol only 43→39 bp (~10%); residual dispersion vs group mean is **38 bp full sample, 20-70 bp for international equity** — genuine mispricing remains.
- **Premium → creations (arbitrage response):** a 1-day 1% premium → **+3.5% shares outstanding** (relative to daily volume); a persistent 1-week 1% premium → +6%. Past premiums predict creations up to ~10 trading days, strongest in the prior 2 days (highly significant).
- **Creations → premium (price pressure / reversal):** new share creation reduces the premium ~1 bp same day + ~1 bp over next 2 days, then no further effect — premium reverts toward zero within ~3 days. Cumulative 1/3/6-month creations predict the *level* of premium (steady-inflow funds trade at a persistent premium).
- **Trading strategy:** simple unlevered long-short on cross-sectional premium → **Carhart alpha ~11%/yr, information ratio 5.2** (all ETFs, *before* transaction costs); alpha rises to **~26%/yr** using only the most mispricing-prone categories (international, muni, corporate/high-yield bonds).
- **Time variation:** dispersion peaked in late-2008 crisis, stayed nontrivial; correlated with **VIX and TED spread** (arbitrage-capital availability) and the average closed-end-fund discount (sentiment).

## Mechanism
The ETF arbitrage band widens exactly where it should: where the underlying is illiquid (junk/muni bonds) or trades in a *different time zone* (international equities — e.g. Japan closes before the US opens, so simultaneous offsetting trades are impossible). A positive ETF premium signals excess demand for the basket that APs cannot instantly arbitrage; they respond by creating shares (and the underlying gets bought), pushing the premium back down within days. Thus the premium is a *price-pressure gauge* for the underlying market, and the cross-section of similar ETFs reveals mean-reverting, tradable mispricing.

## -> Gravity application
A direct, practical instrument for **L1 (flow-sensor)** and **A2/A3** in the ETF/cross-border domain. Concrete uses: (1) **The ETF premium-to-NAV is a real-time, free, daily flow/demand sensor for a country/region basket** — a persistent positive premium on a single-country EM ETF (the WEBS-style country funds Petajisto notes) signals net foreign buying pressure on that market *before* it fully shows in the underlying; feed it into L1 as a fast flow proxy alongside EPFR. (2) The **premium→creation→reversal dynamic (1% → +3.5% shares, reverts in ~3 days)** is a tradable A3/A2 micro-signal: the international-equity ETF premium leads the next-day creation and the underlying basket's catch-up move. (3) The result that **international/illiquid ETFs have the biggest, most persistent mispricings (and the 26%/yr alpha sits there)** maps onto exactly Gravity's EM nodes — where flow detection has the most edge and where price impact (L3) is largest. (4) Premium dispersion's correlation with **VIX/TED** ties the ETF sensor to the global-risk regime (L2), consistent with Converse-Levy-Yeyati-Williams.

## Limitations & caveats
- The 11-26%/yr alphas are **before transaction costs**, in exactly the illiquid international/bond ETFs where costs and price impact are largest — net tradability for an outside investor is far smaller (Petajisto's own framing: this is a measure of inefficiency, not a deployable strategy).
- Sample is 2007-2010, US-traded ETFs; the ETF ecosystem (liquidity, AP competition) has matured considerably since — premium magnitudes today are likely smaller for mainstream funds.
- The premium is a *price-pressure / demand* proxy, not a clean measure of cross-border capital flow; for foreign-domiciled or synthetic ETFs the link to actual underlying-market flow is looser.
- Staleness is *reduced* not eliminated by the group-mean method (requires several near-identical ETFs per group — sparse for some single-country EM baskets).

## Verdict
**Supporting (strong).** Establishes the ETF premium-to-NAV as a real-time, mean-reverting demand-pressure signal that *leads* share creation and underlying trading — precisely the kind of fast, observable flow proxy Gravity's L1 sensor wants, with the largest and most exploitable signal in the international/EM baskets Gravity targets. Pairs with Converse et al. 2018 (ETF amplification) and Petajisto 2011 (index premium) to complete the ETF/mechanical-flow toolkit.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
