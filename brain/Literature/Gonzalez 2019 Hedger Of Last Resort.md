---
title: "Hedger of Last Resort: evidence from Brazilian FX interventions, local credit, and global financial cycles"
authors: "Rodrigo Barbone Gonzalez, Dmitry Khametshin, José-Luis Peydró, Andrea Polo"
year: 2019
venue: "Banco Central do Brasil Working Paper Series No. 509"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [difference-in-differences, loan-level-panel, Khwaja-Mian-FE, matched-administrative-registers, event-study]
alpha: [A3, A5, L2]
markets: [BRA, USA, global]
relevance: 4
pdf: "research/papers/gonzalez_2019_hedger_of_last_resort.pdf"
tags: [gravity/lit]
---

# Gonzalez, Khametshin, Peydró & Polo 2019 — Hedger of Last Resort
> **One-line:** After the May-2013 Taper Tantrum, Brazilian banks with high foreign-debt reliance cut credit (−2.2pp quarterly growth per 1σ of foreign debt; −1.8% firm credit; −0.4pp employment), but the BCB's USD-500m/day FX-swap program ("hedger of last resort", peak ~7% of GDP / 30% of reserves) **halved** every one of those spillover effects.

## Citation
Gonzalez, R. B., Khametshin, D., Peydró, J.-L., & Polo, A. (2019). *Hedger of Last Resort: Evidence from Brazilian FX Interventions, Local Credit, and Global Financial Cycles.* BCB Working Paper Series 509 (Nov 2019).

## The question
Does the global financial cycle (GFC) — US monetary policy, USD strength, FX volatility — transmit into a *local-currency* EM credit crunch with real effects, and can a local central bank's FX-*derivatives* intervention attenuate that spillover?

## Method & data
- **Identification:** two consecutive shocks in a diff-in-diff, plus a 2008–2015 panel.
  - Shock 1: **22 May 2013** Bernanke taper speech (surprise) → EME FX depreciation (BRL −12.5%, India −9.9%, S.Africa −8.9%, Turkey −7.6%, Russia −4.6%; EM equities −7%, spreads +1%).
  - Shock 2: **22 Aug 2013** BCB announces committed daily **USD 500m** non-deliverable forwards (BCB swaps) on B3 — supplying FX insurance without spending reserves.
- **Data:** three matched administrative registers — foreign-credit-flows-to-banks (ROF), BCB credit register (SCR, loan-level), matched employer-employee (RAIS). Domestic banks only (2 foreign banks ~13% share excluded; robust to inclusion). BRL loans only (<1% USD-indexed firms).
- **Cross-section of treatment:** banks' *ex-ante reliance on foreign debt*. Firm / firm×time fixed effects (Khwaja-Mian 2008) absorb credit demand → isolates credit *supply*. Panel uses EME-ex-Brazil FX index to purge BR-specific influence (FX-level vs FX-vol corr 0.8).

## Key findings (with numbers)
- **Credit-supply crunch (loan-level):** 1σ higher ex-ante bank foreign debt → **−2.2pp** lower quarterly credit growth after the taper speech.
- **Firm level:** firms more exposed to high-foreign-debt banks → total credit **−1.8%**; employment **−0.4pp**.
- **Intervention halves the damage:** after the BCB swap-program announcement, the sensitivity of credit growth to bank foreign funding **falls by ~half in absolute terms**; firm-credit and employment reductions also cut roughly in half.
- **Panel (2008–2015):** EME FX depreciation / higher FX vol / tighter US monetary policy → high-foreign-debt banks cut credit supply; effect robust to bilateral BRL-USD FX, and to controls for US & BR monetary policy, VIX, growth, BR political uncertainty. Effect is **attenuated in the post-intervention sub-period** — same-size FX shocks matter less for credit/employment.
- Program scale: open BCB derivative position ~**7% of GDP (≈30% of reserves)** at 2015 peak; replicated by Mexico (Feb 2017), Turkey (Nov 2017).

## Mechanism
Basel II charges unmatched FX exposure >5% of capital, so domestic banks hedge foreign debt by rolling short-dated FX forwards/futures (supplied by global banks/foreigners). When the USD appreciates and FX vol spikes, hedge supply dries up / gets expensive → banks facing higher roll-over hedging cost ration BRL credit → real economy contracts. The BCB sells forwards, compressing forward points and lowering hedging cost — acting as **hedger of last resort** (insurance, not lean-against-wind), without depleting reserves. This is the FX-vol → bank-balance-sheet → local-credit transmission of Rey's GFC.

## -> Gravity application
High-value spillover/regime input for **A3 (lead-lag/spillover)**, **A5 (carry + risk-switch)** and **L2 (regime-detector)**. (1) **Mechanism for the price-consequence of detected USD flow:** USD appreciation + FX-vol spikes are *causally* contractionary for high-foreign-debt EMs — so a detected outflow/USD-strength regime should trade EM credit/equity/FX *risk-off* with conviction (the channel is real, not just correlation). (2) **Intervention as a regime switch:** a credible central-bank FX-derivatives program *measurably halves* the GFC pass-through — Gravity's L2 must flag "hedger-of-last-resort active" (Brazil 2013, Mexico 2017, Turkey 2017) as a state that dampens the flow→price elasticity, sizing the trade smaller. (3) **Cross-EM contagion clock:** the synchronized taper-day depreciations (BR/IN/ZA/TR/RU) are a ready-made A3 spillover cluster — one US shock, many EM consequences, tradeable as a basket. (4) FX *volatility* (0.8 corr with FX level) is a usable, sometimes-cleaner state variable than the FX level itself for the risk-switch.

## Limitations & caveats
- Outcome is *bank credit & employment*, not asset prices/flows directly — the link to tradable price consequence is one inferential step removed.
- Intervention effect identified around two specific 2013 events + one country's program; external validity to other regimes/instruments uncertain.
- Moral-hazard / convertibility / fiscal-cost limitations acknowledged by authors; works only while spot-convertibility credible (large reserves).
- Diff-in-diff treats taper as exogenous surprise; pre-trends and anticipation only partially controlled.
- Domestic-bank focus; foreign banks and USD loans excluded from baseline.

## Verdict
**Core (mechanism + regime).** Among the cleanest causal evidence that USD strength / FX-vol (the GFC) transmits to EM real economies and that FX-derivative interventions sharply dampen the pass-through. Directly informs Gravity's L2 regime states (USD risk-off; intervention-active) and the conviction/sizing of A3 spillover and A5 risk-switch trades on EM FX/equity. Strong supporting-to-core foundation paper.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
