---
title: "Controls on Capital Inflows: Do They Work?"
authors: "José De Gregorio, Sebastian Edwards, Rodrigo O. Valdés"
year: 2000
venue: "NBER Working Paper No. 7645 (later Journal of Development Economics 63(1))"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [reduced-form-IV-TSLS, semi-structural-VAR, tax-equivalence-derivation]
alpha: [A5, L1, L2]
markets: [CHL, global]
relevance: 4
pdf: "research/papers/degregorio_2000_controls_capital_inflows.pdf"
tags: [gravity/lit]
---

# De Gregorio, Edwards & Valdés 2000 — Controls on Capital Inflows: Do They Work?
> **One-line:** Chile's URR/*encaje* shifted debt composition toward longer maturity (short-term debt 19.4%→4.8% of total, 1991→97; a permanent 30% URR cuts short-term flows ~US$750m and raises long-term ~US$1300m) but did NOT reduce *total* inflows or reliably move the real exchange rate — the only robust effect is on maturity, i.e. it penalizes effective (not intended) maturity.

## Citation
De Gregorio, J., Edwards, S. & Valdés, R. (2000). "Controls on Capital Inflows: Do They Work?" NBER WP 7645 (JEL F21/F30/F32/F41).

## The question
Does Chile's market-based inflow control — the unremunerated reserve requirement (URR/encaje) — actually work? Specifically, what are its effects on (i) interest-rate differentials, (ii) the level and composition of capital inflows, and (iii) the real exchange rate?

## Method & data
- Derives the interest-rate-equivalent tax (μ) of the URR under several cases: short vs long investment horizon, reserve-currency choice (USD vs yen), other taxes (4% interest tax, 0.1%/mo credit tax), and a simplified formula μ̃ = i*·(u/(1−u))·(h/k). Builds a "power index" P (reset to 1 each time a loophole is closed, decaying thereafter) to proxy declining effectiveness.
- Reduced-form quarterly flow equations (1988Q1–1998Q2, N=40) by TSLS/IV: short-term inflows/GDP and total inflows/GDP on (i−i*−ê), μ (or P×μ), current-account/GDP, GDP growth, Euromoney credit rank.
- Semi-structural monthly VAR (1991:1–1998:6, 1 lag) ordering URR most-exogenous: URR, domestic UF rate, expected depreciation, short- & long-term real flows, RER depreciation; exogenous = 6m Libor, JPMorgan EMBI.
- BIS cross-country debt-composition comparison.

## Key findings (with numbers)
- **Tax magnitudes:** a 30% URR with 12-month holding ≈ 7% (annual) for 90-day loans, ~2.5% for 12-month. Yen-denomination materially cut the cost until forced to USD-only (Jan-1995). Loopholes erode power over time.
- **Composition is the only robust effect.** Short-term/total external debt fell 19.4% (1990) → 13.4% (1991) → 4.8% (1997) → 5.4% (1998) (Table 3). In reduced forms, the URR coefficient on *short-term* flows is large, negative, significant in essentially all specs — 5–10× the size of the interest-differential coefficient — implying the URR cut quarterly short-term flows by 0.5–1.0 pp of GDP.
- **No effect on TOTAL inflows.** In none of the regressions (or appendix) is the URR significant for total inflows/GDP. Portfolio inflows boomed; arbitrage of the large interest differential continued. ⇒ The URR re-routed, not reduced, capital.
- **Interest rates:** during the URR period there *was* a larger differential, but VAR shows fluctuations in the URR don't significantly move market deposit rates; a permanent 30% URR raises the domestic rate ~130–150 bp (peaks at 6 months, gone by 12). The clear effect is on the *central-bank policy* rate — i.e. the URR accompanied monetary tightening (visible upward MPR trend after 1991).
- **RER inconclusive.** VAR shows a small *depreciation* after a URR shock (≈2.5% for a permanent 30% URR, months 1–4); but the authors' own error-correction work and Valdés-Prieto-Soto find a marginal *appreciation* — net verdict: no reliable RER effect.
- URR shocks are transitory/mean-reverting (driven by Libor and loophole-closing); effects die ~8 months.

## Mechanism
A fixed-cost-per-loan reserve requirement is proportionally heavier on short maturities, so it taxes short-term/effective-maturity inflows and tilts the maturity structure — but agents arbitrage around it (yen denomination, ADR/Chapter-XIV loopholes, relabeling short debt as trade credit), so the level of total inflows and the RER are largely unaffected. A longer-maturity liability structure *may* lower the country-risk premium (Cordella), which can paradoxically *attract* inflows and appreciate the currency — explaining why net-flow and RER effects are empirically elusive.

## -> Gravity application
- **L2 regime-detector / A5 carry context:** Tells Gravity that inflow controls of the Chilean type do NOT shut off the carry/interest-differential flow — total inflows persist. So when a country imposes a Chile-style URR, Gravity should *not* read it as a hard stop on detected inflow (the A5 carry signal stays valid); instead expect a *maturity* shift (less short-term/hot money, more long/portfolio). The price-relevant short-term-flow leg shrinks, the longer-term leg grows.
- **L1 flow-sensor:** The maturity-composition shift is the measurable footprint. Gravity's CHL flow features should track short-term-debt share (BIS/CBC) as the URR-sensitivity gauge; a falling short-term share under an active URR is the signature, but total non-FDI inflow is the carry signal.
- **A5 risk-switch:** The 130–150 bp permanent rate wedge a 30% URR sustains is a measurable carry premium the control *protects* — useful for sizing the interest-differential leg when a managed regime + URR coexist (cf. Cowan 2007).
- **L5 validation / caution:** The paper is a methodological warning — net flows and RER respond ambiguously to a policy that clearly bites composition. Gravity should validate flow signals on *gross/short-term* legs, not net or RER, when controls are present, or it will find "no effect" spuriously (the Laurens-Cardoso relabeling bias the authors flag).

## Limitations & caveats
- Small samples (N=40 quarterly; monthly VAR 1 lag). The URR power index P is explicitly *subjective*. Relabeling (short→trade credit) contaminates the composition result — the very effect they claim is robust may partly be reclassification.
- RER result flatly contradicts the authors' own companion paper — they concede it's "inconclusive."
- Endogeneity heavily caveated (controls tightened when inflows surge); IV/VAR only partially address it. Chile-specific institutional setting (UF indexation, formal/informal FX market, low corruption enabling administration).

## Verdict
**Supporting.** The rigorous mechanics behind the Cowan-De-Gregorio 2007 narrative — same URR, harder econometrics. Useful to Gravity mainly as a prior for the A5 carry sleeve and L2 regime layer: market-based inflow controls reshape maturity, not the carry flow itself, and their RER/net effects are too weak to trade. Read alongside Cowan 2007 (both) and the Banrep/Colombia control papers for cross-country generality.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
