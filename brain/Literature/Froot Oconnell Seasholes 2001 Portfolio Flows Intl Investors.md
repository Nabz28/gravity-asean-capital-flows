---
title: "Institutional Portfolio Flows and International Investments"
authors: "Kenneth A. Froot, Tarun Ramadorai"
year: 2008
venue: "The Review of Financial Studies, v21 n2 (published version of Froot–O'Connell–Seasholes-lineage State Street flow work)"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [VECM, panel-VAR, orthogonalized-impulse-response, closed-end-fund-twin-asset, Lee-Ready-trade-signing, Newey-West]
alpha: [A1, A3, L1, L3, L5]
markets: [global, KOR, TWN, THA, BRA, MEX, IDN, IND, MYS, PHL, JPN]
relevance: 5
pdf: "research/papers/froot_oconnell_seasholes_2001_portfolio_flows_intl_investors.pdf"
tags: [gravity/lit]
---

# Froot & Ramadorai 2008 — Institutional Portfolio Flows and International Investments

> **One-line:** Using a closed-end-fund twin-asset trick to separate *information* from *price pressure*, cross-border institutional flows forecast NAV and price returns **by the same magnitude** (emerging markets: both jump ~20 bps on impact, converge to a **permanent ~45 bps** per 1 bp flow shock) → flows carry **information, not transient pressure**; whereas closed-end-fund order flow forecasts price (peaks ~26 bps) that **partly reverts** to a permanent ~17–18 bps → that's **short-run price pressure**.

> **Note on manifest:** the manifest filename is `froot_oconnell_seasholes_2001`, but this PDF is the published **Froot & Ramadorai (2008, RFS)** "Institutional Portfolio Flows and International Investments." It is the direct descendant of, and repeatedly cites, FOS (2001 JFE); the flow data (State Street custody) and findings are the same lineage. Treated here as the FOS-2001-cluster paper.

## The question
Two rival explanations for why foreign/institutional cross-border flows predict equity returns: (1) **price pressure** — flows temporarily absorb liquidity and push price away from fundamentals, then revert; (2) **information** — foreign investors trade ahead of fundamentals, so the price move is permanent. Long-horizon "is it temporary?" tests can't distinguish them (low power; changing fundamentals themselves create transitory expected-return moves). Can a cleaner experiment separate the two *without relying on follow-on prices*?

## Method & data
- **The twin-asset identification (the core innovation):** closed-end country funds have **two prices for the same cash flows** — the **NAV** (set in the local foreign equity market) and the **NYSE/AMEX price** (set in New York). Price pressure is location-specific; information is common. So: do flows into the *underlying* (NAV) assets move the NY *price* as much as the NAV? Do closed-end-fund *order flows* in NY move the NAV as much as the price? If a flow moves *both twins equally* → information; if it moves the *local* twin more and forecasts the **discount** (NAV−price) → price pressure.
- **Flow data:** **State Street Corporation** global-custody flows (~40% of US mutual-fund assets, ~$7tn under custody) — cross-border equity flows identified by settlement currency, excluding domestic-investor trades. **Weekly, 25 countries, 12-Aug-1994 to 24/31-Dec-1998** (229 weeks). Representative: 68–75% monthly correlation with total foreign net equity inflows where comparable (Thailand, Japan). Flows scaled by MSCI market cap (basis points). 8 developed + 17 emerging markets.
- **Closed-end-fund data:** 39 NYSE/AMEX country funds (CDA Wiesenberger, survivorship-free), 8,919 fund-weeks. NY order flow (NOI) signed via **Lee-Ready (1991)**, split into large (>$20k, ~institutional) and small (<$5k, ~retail) trades from TAQ.
- **Model:** a **vector error-correction model (VECM)** in [flow, NOI, NAV return, price return] with the discount D as the error-correction term; estimated OLS equation-by-equation on unbalanced panels; **orthogonalized impulse responses** (Hasbrouck 1991, ordering flow→NOI→NAV→price); Newey-West / Rogers SEs (3 weekly lags); jackknife OIRF SEs.

## Key findings (with numbers)
- **Cross-border flows forecast NAV returns, concentrated in emerging markets.** First two flow lags positive & significant; weekly adjusted R² **>1% for most EMs, up to ~17% (Singapore)** — very high for return-forecasting regressions (vs near-zero at quarterly/annual horizons in Goyal-Welch).
- **Information, not price pressure, for cross-border flows (the headline):** OIRF of NAV and NY price to a **1 bp cross-border flow shock** — for emerging markets **both jump instantly to ~20 bps and rise to a common permanent ~45 bps** by week 25; the responses are **statistically indistinguishable**. Tiny initial NAV-over-price gap (~4 bps) hints at slight pressure but is insignificant → the move is **permanent / informational**. Holds **in and out of the Asian-crisis** sub-period and under reversed orderings.
- **Price pressure, for closed-end-fund order flow (the contrast):** NOI forecasts the NY **price** return; OIRF — for EMs the **price response peaks at ~26 bps and reverts to a permanent ~18 bps**, while the **NAV drifts around ~5 bps then rises to meet it at ~17 bps**, closing the discount only after ~100 weeks. Same permanent ~17 bps for both twins → information *eventually* incorporated, but a clear **transient ~8 bps of price pressure** that mean-reverts.
- **Large vs small trades:** large-trade (>$20k, institutional) closed-end flows positively forecast **both** NAV and price with near-identical coefficients (information); the short-run price-pressure wedge is in the order flow generally.
- **Trend-following vs trend-reversing (A3-relevant):** cross-border flows are **trend-following after *absolute* return shocks** (symmetric NAV+price moves = genuine fundamentals) but **trend-reversing after *relative* return shocks** (asymmetric = discount changes, presumed mean-reverting). Interpretation: institutions buy a local rally **only if** a distant twin with the same fundamentals also rose; if only the local price rose (discount widened), they *sell* — i.e. they trade on rationally-computed expected returns, behaving in a *stabilizing* way (echoes Froot-Ramadorai 2005 on FX, Cohen-Gompers-Vuolteenaho 2002).
- Flow volatility is high: weekly SD ≈ 3.5× the weekly mean for both DM and EM ("hot money").

## Mechanism
Foreign institutions act on superior reading of *local-market-wide* fundamentals (consistent with Seasholes 2004), so their flows move the asset's value in *both* trading locations permanently — information. Pure order flow in the NY closed-end fund, by contrast, soaks up local NY liquidity and temporarily dislocates the NY price from NAV (price pressure), which arbitrage/liquidity slowly undoes. The trend-following-on-absolute / reversing-on-relative pattern says institutions chase fundamentals but fade location-specific dislocations — a built-in stabilizer.

## -> Gravity application
This is a **foundational paper for Gravity's entire thesis** — it is the cleanest demonstration that *detected institutional flow carries information and a largely permanent price consequence*, with a sourced impact magnitude and a method to separate the tradable (transient) from the permanent component.
1. **L1/L3 core elasticity — sourced impact number:** **~45 bps permanent price impact per 1 bp (of market cap) cross-border flow shock** in EMs, ~20 bps on impact. This is a directly usable L3 transfer-function coefficient for the equity leg: detect the flow (in bp of mkt cap), map to a basis-point price target.
2. **A1 — the consequence is mostly PERMANENT (don't fade it):** because cross-border institutional flows are *informational*, the induced price move does **not** mean-revert — this is the opposite of a price-pressure trade. Gravity's A1 flow-momentum on detected *real institutional* flow should hold for the permanent move, not bet on reversal. (Contrast: closed-end-fund order flow is ~30% transient and *does* revert — fade that.)
3. **L5 — twin-asset diagnostic to classify flow type:** the NAV-vs-price (discount) split is a template for Gravity's validation layer to *test whether a detected flow is information or pressure* in any market with cointegrated twin/dual-listed assets (ADRs, A/H shares, CNH/CNY, dual-listed funds). If the flow forecasts the discount → tradable reversion (price pressure); if it moves both twins equally → permanent (momentum).
4. **A3 — stabilizing, fundamentals-conditioned momentum:** the trend-following-on-absolute / reversing-on-relative result tells Gravity's lead-lag/spillover engine *when* flow-momentum is genuine (both related markets move together) vs a fadeable dislocation (one market diverges). Condition A1/A3 signals on cross-market (twin) co-movement.
5. **L1 data realism:** State Street custody flows lead public TIC data (which only start 2002, monthly) and correlate 68–75% with BoP net equity inflows — validates using broad institutional-custody/EPFR-style flow as Gravity's real-time L1 sensor, and that **weekly** flow has real return-forecasting content (R² up to 17%).

## Limitations & caveats
- **Sample 1994–1998, weekly, equity-only**, 25 countries dominated by the closed-end-fund universe of the era — pre-ETF, pre-modern-EM-integration; the ~45 bps elasticity is a 1990s emerging-market number that may not hold at today's depth/liquidity.
- The twin-asset cleanliness is imperfect: NAV and NY price can differ for fundamental reasons (segmented discount rates, expectations, transaction costs), and the price-pressure identification assumes *local* (not distant) flows exert the pressure — the authors grant prices across segmented markets could co-react for non-fundamental reasons.
- Closed-end-fund discounts are noisy; trade-size-classified order flow is a noisy proxy for investor-group demand (exact identification "difficult").
- Findings are about *equities* and *forecasting*; the permanent vs transient split is robust but the magnitudes are OIRF point estimates with jackknife bands, not structural causal effects.
- Single-custodian data (State Street) — representative but one institution's client base.

## Verdict
**Core** — one of the most load-bearing papers in the batch for Gravity's central claim ("detect flow, trade the price consequence"). It (a) proves cross-border institutional flow is *informational with a permanent ~45 bps/bp price impact* — exactly an A1/L3 tradable signal that should be ridden, not faded; (b) gives a clean *twin-asset method* to separate permanent (information) from transient (price-pressure) flow consequences for L5; and (c) characterises the stabilizing, fundamentals-conditioned nature of institutional trend-following for A3. Foundational for the equity-flow leg.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
