---
title: "Malaysian Capital Controls: Macroeconomics and Institutions"
authors: "Simon Johnson, Kalpana Kochhar, Todd Mitton, Natalia Tamirisa"
year: 2007
venue: "In 'Capital Controls and Capital Flows in Emerging Economies' (Edwards ed.), NBER / University of Chicago Press, ch. 11 (pp. 529-574)"
type: literature-note
category: "Cross-Sectional Allocation Index"
methods: [event-study, cross-sectional-OLS, political-connections, heteroskedasticity-robust]
alpha: [A2, A4, L3, L5]
markets: [MYS]
relevance: 4
pdf: "research/papers/nber_malaysian_capital_controls_macro_institutions.pdf"
tags: [gravity/lit]
---

# Johnson, Kochhar, Mitton & Tamirisa 2007 — Malaysian Capital Controls: Macro & Institutions

> **One-line:** A *cross-sectional* event study of the Sep-1998 controls: political connection cost firms **−7.5pp** of return during the Jul-1997→Aug-1998 crisis (t=−2.97), then PM-connected firms *gained* **+19.9pp** (all firms, t=2.98) — financial PMC firms **+40.3pp** (t=3.02) — in the single month the controls hit; ~$5.7bn of crisis market-value loss and ~$1.3bn of the September gain were attributable to connections, which were worth **12-23% of firm value**.

## Citation
Johnson, S., Kochhar, K., Mitton, T., & Tamirisa, N. (2007). "Malaysian Capital Controls: Macroeconomics and Institutions." In S. Edwards (ed.), *Capital Controls and Capital Flows in Emerging Economies: Policies, Practices and Consequences*, ch. 11, pp. 529-574. NBER / University of Chicago Press. (Conference Dec 2004; published May 2007. Firm-level analysis draws on Johnson & Mitton 2003.)

> NOTE ON THE FILE: 47-page published NBER chapter. Two distinct halves — a macro review (siding cautiously with the "inconclusive" verdict on Kaplan-Rodrik) and an original **firm-level cross-sectional** event study. The firm-level half is the contribution and the part with real, replicable coefficients.

## The question
Two views of capital controls are tested. (1) *Macro view* (Krugman/Rodrik): controls stabilise a panic-driven crisis. (2) *Institutional view* (Rajan-Zingales): controls are part of the plumbing of "relationship capitalism" — they let politicians channel resources to favoured firms. Testable firm-level implications: politically connected firms should (a) suffer *more* when the crisis erodes the government's ability to grant favours, and (b) gain *more* when controls restore the state's capacity to support particular firms.

## Method & data
- **Macro half:** narrative + review; concludes the macro debate is "inconclusive" (controls worked in that they weren't circumvented, but were never seriously tested; no convincing evidence of adverse macro consequences).
- **Firm-level half (the core):** cross-sectional OLS on monthly dividend-inclusive ringgit stock returns. Sample = all Malaysian firms in Worldscope (~302-424 obs depending on spec). Connection dummies from Gomez & Jomo (1997): "politically connected," split into **PMC** (prime-minister-Mahathir-connected) and **FMC** (finance-minister-Anwar-connected, who *lost* power Sep-1998).
- Model (eq. 1): `Return_i = α + β·Connection_i + δ·Size_i + φ·Leverage_i + Industry_i + ε_i`. Size = log total assets; leverage = debt/assets; 12 Campbell (1996) industry dummies; heteroskedasticity-robust t-stats. (No betas — pre-crisis betas computable for only 65% of firms; results robust on that subsample.)
- Two windows: **crisis** = Jul-1997→Aug-1998 (Table 11.2); **controls/rebound** = month of Sep-1998 (Table 11.3). The Anwar-vs-Mahathir split is the key identification trick — same controls, but only PM-connected firms should gain, while FM-connected (Anwar) firms should not, ruling out generic "connected = different" confounds.

## Key findings (with numbers)
- **Crisis window (Jul-1997→Aug-1998):** politically connected → **−7.5pp** return (nonfinancial, t=−2.97), −7.7pp (financial, t=−3.42), −7.7pp (all, t=−3.88), all sig at 1%. Split: PMC −7.9pp (t=−2.78), FMC −5.9pp (insig for nonfinancial). Raw avg decline 83% (connected) vs 77.7% (unconnected). Larger size → higher returns; higher leverage → lower.
- **Controls window (Sep-1998):** politically connected → **+13.8pp** (all firms, t=2.42, sig 5%); +8.1pp nonfinancial (insig), **+28.5pp financial (t=2.69, sig 1%)**. Raw rebound 53.2% (connected) vs 37.1% (unconnected).
- **The clean PMC-vs-FMC contrast (Table 11.3):** **PMC +19.9pp (all, t=2.98, sig 1%)**; financial PMC **+40.3pp (t=3.02)**; nonfinancial PMC +13.0pp (t=1.76, sig 10%). FMC (Anwar) −6.3pp (all, insig) / −11.6pp (nonfinancial, insig). Net PMC−FMC spread ≈ 24.6pp among nonfinancials. → only the *still-in-power* connection paid off.
- **Economic significance:** ~$5.7bn of connected firms' crisis value loss attributable to connections; ~$1.3bn incremental September gain. Connections ≈ **12-23% of firm value** (matches Fisman 2001 for Indonesia). Connections explain ~3.4% of total / ~25% of *systematic* return variation in Sep-1998 (R² 0.109→0.143); ~2.7% in the crisis window (R² 0.210→0.237).
- **Foreign-access cross-check:** connected firms *without* foreign capital access outperformed connected firms *with* it when controls hit — consistent with controls binding on cross-border finance (Johnson & Mitton 2003).

## Mechanism
Controls did double duty. Macro: severing the offshore-ringgit channel let the state reflate. Institutional: by isolating the economy from international capital, controls restored the government's capacity to direct credit/subsidy to favoured (PM-connected) firms — so the value of a *Mahathir* connection jumped exactly when controls were imposed, while an *Anwar* connection (Anwar fired hours after the peg) was repriced to ~zero. The cross-sectional return spread is the market pricing the expected NPV of state favours, switched back on by the control regime.

## -> Gravity application
- **A2 cross-sectional market-neutral L/S — this is the most directly Gravity-relevant Malaysia paper.** It demonstrates a *priced cross-sectional characteristic* (political connection) that flips sign on a discrete flow/policy event, with clean long/short structure (long PMC, short FMC; or long-connected/short-unconnected). The transferable lesson: **on EM index/policy events, a firm-level connection/ownership characteristic can carry a large, significant, event-conditional return spread** (here ±8-40pp). For Gravity's A2 engine in EM equities, add a *political-connection / state-ownership characteristic* to the cross-sectional model and let its loading switch with the regime (controls-on / sovereign-stress).
- **A4 mechanical flows / L3 signal:** the controls→favoured-firm channel is a state-driven mechanical reallocation — connected names get a non-market bid. Tag MYS (and analogous EM) state-linked/GLIC names so detected aggregate flow is decomposed into a market-priced part and a policy-directed part.
- **L5 validation:** the PMC-vs-FMC design is a model identification template — use a *within-event placebo* (a connection that should NOT pay off) to rule out generic confounds when attributing event returns to a characteristic.

## Limitations & caveats
- Single country, single event-month for the controls window — Sep-1998 is one observation; magnitudes are large but the window is thin.
- Connection coding (Gomez-Jomo 1997) is binary and somewhat subjective; no continuous "connection intensity."
- No abnormal returns (raw, not beta-adjusted) for the main sample due to data; robust only on the 65% subsample with betas.
- R²-attributable share of connections is modest (~3% of total variation); the big coefficients sit inside a noisy cross-section.
- Macro half adds little new — it is a literature review that politely declines to adjudicate Kaplan-Rodrik.
- c.2004 vintage, controls long lifted — the *method* transfers, the specific Malaysian numbers do not trade.

## Verdict
**Core (for the A2 cross-sectional engine).** The standout of the Malaysia batch for Gravity's actual trading logic: a rigorous demonstration that a firm-level characteristic (political connection / state linkage) carries a large, significant, *regime-switching* cross-sectional return spread around a flow/policy event — with a clean placebo (PMC vs FMC) identification template Gravity should copy. Relevance 4.

**Category:** [[Cross-Sectional Allocation Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
