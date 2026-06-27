---
title: "Singapore's Exchange Rate Policy"
authors: "Monetary Authority of Singapore (MAS)"
year: 2001
venue: "MAS Monograph / Information Paper (February 2001)"
type: literature-note
category: "Country Microstructure Index"
methods: [policy-description, descriptive-statistics, BEER-equilibrium-exchange-rate, event-narrative]
alpha: [L2, A5, L1]
markets: [SGP]
relevance: 4
pdf: "research/papers/mas_2001_singapore_exchange_rate_policy.pdf"
tags: [gravity/lit]
---

# MAS 2001 — Singapore's Exchange Rate Policy (the BBC band)

> **One-line:** Singapore runs monetary policy *through* the trade-weighted SGD (NEER) inside an undisclosed band with "lean against the wind" intervention — so for SGP, FX flow consequences are state-dependent on band position, not free-floating; the NEER (+74% 1980→Q2 2000) is the policy instrument, not an outcome.

## Citation
Monetary Authority of Singapore (2001). *Singapore's Exchange Rate Policy.* MAS information paper, February 2001. 19pp.

## The question
A self-description by the central bank of *how* and *why* Singapore manages the SGD. Four explicit questions: (1) how does MAS avoid volatile moves in its own rate; (2) how does it cope with large swings in industrial-country currencies (USD/JPY/DM); (3) why neither a hard peg nor a free float; (4) what gives the system credibility. Not an econometric paper — a primary-source policy doctrine document.

## Method & data
Descriptive: traces the SGD NEER/REER 1981–2000 with charts, standard-deviation volatility comparisons, FDI/current-account/BoP ratios, and a narrative event decomposition into four regime phases. References (in footnote 9) the empirical finding that *uncovered interest parity holds for the SGD* — domestic rates are "almost entirely determined by parity with offshore USD rates adjusted for exchange rate expectations." Underlying equilibrium-REER is referenced via "econometric studies" (BEER-type) without showing the regression.

## Key findings (with numbers)
- **The BBC regime made explicit:** SGD managed against a trade-weighted **B**asket, inside an undisclosed **B**and, on a **C**rawl — MAS intervenes only when the rate threatens to exit the band; "leans against the wind"; policy band reviewed on a **~3-month cycle.**
- **Long-run appreciation:** NEER +74%, REER +92% between end-1980 and Q2 2000. Against USD ≈ +20% (Mar 81–Sep 00), +25% vs DM, but **−40% vs JPY.**
- **Managed-float lowers volatility:** SGD NEER std dev **1.48%** (Q1 81–Q2 00) vs **3.52% USD** and **4.61% JPY.** Pegging SGD to USD would *raise* its vol vs JPY (3.42 vs actual 3.01) and DM (3.25 vs 2.92) — the basket genuinely dampens third-country vol.
- **Interest-rate subordination:** choosing the FX rate as target means MAS *gives up* control of domestic rates; SGD rates sit **below USD LIBOR**, reflecting expected SGD appreciation (a structural negative carry — see Mechanism).
- **Crisis behaviour (the key flow signal):** in the Asian crisis the SGD fell from S$1.43/US$ (Jun 97) to ~S$1.76/US$ (Oct 00) against the USD, yet the **NEER strengthened** because MAS let it rise *above* the band rather than force a sharper USD depreciation, then brought it back inside months later once markets stabilised.
- **Structural support for the peg-like behaviour:** FDI inflows averaged **9.6% of GDP since 1981** (vs 0.3–6.3% for regional peers); fiscal surpluses ~4.3% of GDP; CPF + government surpluses parked at MAS give it a liquidity lever to defend the rate without bond-market financing needs.

## Mechanism
Because Singapore is small and import-heavy, domestic inflation is set by import prices × the exchange rate, so the FX rate (not interest rates / money supply) is the effective monetary lever. By the policy trilemma, fixing the exchange-rate path while keeping the capital account open forces MAS to surrender rate control → domestic rates are pinned by covered/uncovered parity to USD rates minus the expected-appreciation term. This generates a *persistent* structural feature: low/negative SGD-USD carry compensated by trend SGD appreciation. The band + lean-against-the-wind means SGD reactions to capital flows are **asymmetric and bounded**: inside the band MAS lets the market move the rate; at the edges it intervenes, capping the price consequence of flow.

## -> Gravity application
- **L2 regime-detector (primary use):** SGP is a *band-managed* currency, not a free float. The Gravity flow→price map for SGD must be **conditioned on estimated band position**: detected inflow → SGD-up price consequence is *muted near the strong edge* (MAS leans against further appreciation) and *amplified mid-band*. Hard-code SGP as a "managed-NEER" regime so A1 flow-momentum doesn't naively extrapolate FX appreciation that MAS will cap. Use the published NEER/policy-band logic as the regime prior.
- **A5 carry + risk-switch:** the doc *confirms* SGD as a structurally low-yielding, low-vol, appreciation-trend currency (rates below USD LIBOR by design). That makes SGD a natural **funding currency in carry / a defensive long in risk-off** — its NEER strengthened in the Asian crisis even as USD/SGD rose. Treat SGD as a safe-haven-tilted Asian funding leg in A5.
- **L1 flow-sensor calibration:** because MAS intervention is endogenous to flows, *observed* USD/SGD moves understate flow pressure. Cross-check FX-implied flow against the NEER deviation from band-centre; divergence (rate pinned at edge while flow continues) is the high-conviction detected-flow signal.

## Limitations & caveats
- Self-authored policy doctrine, not independent research — no regressions, t-stats, or out-of-sample tests shown; the BEER "econometric studies" and the UIP-holds claim are asserted, not demonstrated here.
- **The band is undisclosed** (width, centre, basket weights all secret) — Gravity can only *estimate* band position, never observe it, so the regime conditioning is itself a noisy filter.
- 2001 vintage: pre-GFC, pre-CNH, pre-2010s reserve-management era; weights and the band's slope have been re-centred many times since. Use the *mechanism*, not the era-specific magnitudes.
- Says nothing about equity/bond portfolio flows directly — it is an FX/monetary doc; equity-flow consequence for SGP must come from other notes.

## Verdict
**Supporting (verging on core for SGP).** Not a tradable-signal paper, but it is the authoritative description of the *one regime fact* that most changes how Gravity must treat Singapore: SGD price consequences of flow are band-capped and MAS-endogenous. Essential as the L2 regime prior for the SGP dossier; mishandling it would make A1/A5 systematically over-predict SGD moves.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Carry & Currency Risk Index]]
