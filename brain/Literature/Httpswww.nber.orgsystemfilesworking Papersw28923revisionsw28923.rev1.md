---
title: "Five Facts about the UIP Premium"
authors: "Şebnem Kalemli-Özcan, Liliana Varela"
year: 2021
venue: "NBER Working Paper No. 28923 (June 2021, revised June 2021)"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [panel-regression, currency-fixed-effects, local-projections, Fama-regression, EPU-text-index, two-way-clustering]
alpha: [A5, A1, A3, L2, L3]
markets: [global]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw28923revisionsw28923.rev1.pdf"
tags: [gravity/lit]
---

# Kalemli-Özcan & Varela 2021 — Five Facts about the UIP Premium

> **One-line:** Using *survey* exchange-rate expectations for 34 currencies (1996–2018), the UIP premium is **a genuine risk premium in EM but a forecast-error artefact in AE**: a 1pp rise in capital inflows/GDP cuts the EM UIP premium by **~0.5pp**, the VIX (p25→p75) raises it **~3pp** (and ~9pp at Lehman scale), and once **local policy uncertainty (EPU)** is controlled, the inflow–premium link *vanishes* — the premium is the price of EM policy risk, charged via the interest-rate differential.

## Citation
Kalemli-Özcan, Ş. & Varela, L. (2021). "Five Facts about the UIP Premium." *NBER Working Paper No. 28923*, June 2021. JEL E0, F0. (Earlier title: "The Exchange Rate and Interest Rate Disconnect: The Role of Capital Flows and Risk Premia.")

## The question
Why does Uncovered Interest Parity fail, and does it fail the *same way* in advanced economies (AE) and emerging markets (EM)? Rather than infer expectations from realized FX (the Fama approach, which assumes FIRE + CIP), the authors measure the **exact theoretical UIP premium** using *surveyed* expected exchange rates, then ask what drives it: global risk (VIX), capital inflows, and local economic-policy uncertainty (EPU). Crucially: is the premium *risk compensation* or *expectational error*?

## Method & data
- **Object:** the UIP premium in logs, λᵉ_{t+h} = (iₜ − iᵁˢₜ) + (sₜ − sᵉ_{t+h}) = **IR-differential term + ER-adjustment term**, at 12-month horizon (3-month as robustness). λᵉ = 0 means UIP holds.
- **Data:** 34 currencies — **12 AE + 22 EM** — monthly, **1996m11–2018m12**. Interest rates from Bloomberg, spot FX from IMF/IFS, **expected FX from Consensus Economics surveys** (avg 55 forecasters/AE currency, 17/EM; same global banks forecast both groups, so results aren't driven by forecaster heterogeneity). VIX from FRED. Capital inflows = changes in gross debt liabilities (IMF/IFS), interpolated to monthly à la Miranda-Agrippino & Rey. Fixed-FX-regime country-months dropped (Ilzetzki-Reinhart-Rogoff). N ≈ 3,577 EM + 2,285 AE obs.
- **Local risk measure:** a hand-built **EPU index** (Baker-Bloom-Davis methodology via Factiva on international newspapers — FT, Reuters, WSJ; adds words "capital controls, expropriation, nationalization, corruption" for EM), plus **ICRG** components (government policy risk = investment profile + democratic accountability; confidence risk = socioeconomic risk).
- **Identification:** panel regressions with **currency fixed effects**, regressors lagged 1 month, **two-way (currency × time) clustered SEs**. Fama regressions for the classic puzzle. **Jordà local projections** (dynamic panel) for overshooting / predictability-reversal dynamics.

## Key findings (with numbers)
- **Levels (Table 1):** mean UIP premium **4.0% in EM** vs **0.9% in AE**. In EM the **IR differential is the bulk** (mean 5.1pp, the ER-adjustment is −1.1pp); in AE the two terms roughly offset (0.3pp vs 0.7pp). EM premium volatility (σ=6.0%) is driven by IR-differential volatility (σ=7.7%).
- **Fact 1 — VIX & inflows.** Corr(VIX, λᵉ) = **0.65 EM, 0.39 AE**. Only in EM is the premium **negatively** correlated with capital inflows. Panel A coefficient: **1pp ↑ inflows/GDP → −0.5pp UIP premium** in EM (β = −0.005***, channeled through the IR differential, β = −0.005**); **insignificant in AE**.
- **Fact 2 — different VIX channel.** EM: Corr(VIX, IR diff) = 0.44 vs Corr(VIX, ER adj) = −0.06 → VIX hits the premium **through rates**. AE: Corr(VIX, ER adj) = 0.26 > Corr(VIX, IR diff) = 0.16 → VIX hits the premium **through expected FX**. Panel B: Log(VIX) β = **0.059*** EM**, 0.035*** AE; VIX alone lifts R² to ~0.15 (EM). p25→p75 VIX ≈ **+3pp EM premium**; a Lehman-scale (+150%) VIX jump ≈ **+9pp**.
- **Fact 3 — local policy uncertainty.** Corr(EPU, λᵉ) = **0.50 EM vs 0.02 AE**. Panel C: EPU β = **0.011** EM** (through IR diff, 0.007***); **once EPU enters, the capital-inflows coefficient loses significance** (−0.005 → −0.001*), while VIX stays strong. p25→p75 EPU ≈ +1pp EM premium. ICRG government-policy-risk and confidence-risk variables confirm this and **survive dropping recent-defaulter countries** → it is *policy* risk, not just default risk.
- **Fact 4 — no overshooting / reversal puzzles in expectations.** Local projections: an EM IR-differential shock from a policy-uncertainty shock produces a **persistent** premium (expected depreciation never offsets the rate gap). None of this holds in AE.
- **Fact 5 — Fama puzzle survives only in EM.** In *expectations*, the classic Fama puzzle **disappears in AE** but **remains in EM**. Forecast errors are *systematically* (negatively) correlated with the IR differential in AE (over-react then under-react), but *not* systematically correlated in EM (investors always over-predict EM depreciation). Illustrative Fama coefficients: ~**0.2 (AE)** → ~80% predictable excess return; ~**0.6 (EM)** → ~40%.

## Mechanism
Global investors charge EM an **"excessive" risk premium for idiosyncratic policy uncertainty** — expropriation risk, profit-repatriation risk, weak government accountability — *over and above* expected and actual depreciation. This premium is **priced into the interest-rate differential**, which is why capital inflows (which lower local rates) co-move negatively with it, and why the inflow link is just a reflection of the underlying policy-risk channel. In AE, the premium is small and is essentially a deviation-from-FIRE expectational artefact transmitted through expected-FX revisions, not a risk price.

## -> Gravity application
This is a **regime/carry foundation for A5 and L2**, and a discipline on what flow signals mean in EM vs AE.
1. **A5 carry + risk-switch — the core use.** The paper says the EM carry premium is *risk compensation that spikes with VIX and local EPU*. Gravity's A5 should treat **EM carry as a risk-on trade that the VIX/EPU regime gate must throttle**: when VIX rises or local EPU spikes, the detected price consequence is **premium widening = currency depreciation pressure**, not a carry opportunity. This is the empirical justification for a risk-switch on the carry book.
2. **L2 regime detector — two switches, not one.** VIX (global) *and* a country-level policy-uncertainty proxy (text-based EPU or ICRG investment-profile) are *separately* significant in EM. Gravity's regime layer should carry **both a global gate (VIX) and a per-country local-risk gate** — the local one is what differentiates EM names and is the dimension Gravity can cross-sectionally exploit.
3. **A1/A3 reading of inflows.** "1pp inflows → −0.5pp UIP premium" is a **detect-flow → price-consequence elasticity** in the right spirit: inflows compress the rate differential and push expected appreciation. But the paper warns the *raw* inflow–premium correlation is **confounded by policy risk** — so Gravity must condition flow signals on the local-risk regime before sizing, or risk trading a policy-risk proxy rather than a flow.
4. **AE vs EM split for the whole book.** The transmission channel differs by group (rates in EM, expected-FX in AE). Gravity should **not pool** AE and EM in one carry/flow model; calibrate the price-consequence mapping separately.

## Limitations & caveats
- **Drivers → premium, survey-based** — it explains *why* the premium exists and co-moves; it is **not** a tradable flow→price backtest and reports no Sharpe. Gravity gets a regime structure and an elasticity, not a strategy.
- Relies on **Consensus survey expectations** (country-average, not individual forecasts) and on **interpolated monthly** capital flows — both measurement-heavy.
- EPU is a **hand-constructed text index**; Colombia dropped (no EPU), so EM falls 22→21 in the EPU regressions.
- Fixed-FX country-months excluded by construction → the result is conditional on floating/managed regimes (fine for Gravity's tradable universe, but not universal).
- R² are modest (premium R² ~0.18 EM even with all regressors) — lots of premium variation is unexplained.

## Verdict
**Core (regime/carry foundation)** — one of the cleanest statements that the EM currency-risk premium is *priced policy risk that spikes with global + local uncertainty*, with usable elasticities (inflows −0.5, VIX p25→p75 +3pp). Directly load-bearing for A5's risk-switch and L2's dual (global + local) regime gate, and a standing warning that raw flow–premium correlations in EM are confounded by policy risk. Keep cited wherever Gravity justifies conditioning carry/flow signals on a regime.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
