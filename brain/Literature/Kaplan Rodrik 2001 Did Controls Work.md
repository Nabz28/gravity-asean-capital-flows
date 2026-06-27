---
title: "Did the Malaysian Capital Controls Work?"
authors: "Ethan Kaplan, Dani Rodrik"
year: 2000
venue: "NBER Currency Crises conference paper (First Draft, Dec 2000)"
type: literature-note
category: "Backtest & Validation Index"
methods: [difference-in-differences, time-shifted-DiD, event-study, financial-pressure-index, panel-regression]
alpha: [A1, A5, L2, L5]
markets: [MYS, KOR, THA, IDN]
relevance: 4
pdf: "research/papers/kaplan_rodrik_2001_did_controls_work.pdf"
tags: [gravity/lit]
---

# Kaplan & Rodrik 2000 — Did the Malaysian Capital Controls Work?

> **One-line:** Methodology is the lesson: a naive (conventional) DiD makes the controls look *bad* (Malaysia's post-Sep-1998 growth −15pp vs Korea), but a **time-shifted DiD** — aligning each country on its *own* crisis-response date instead of the calendar — flips the sign and makes them look *good* (Malaysia's industrial-output drop **9.8pp smaller** than Korea's, stock market **+30.2pp**, currency **27.1% less depreciation**, reserves **+14.9%**, all significant). The "treatment" date, not the data, drove every prior conclusion.

## Citation
Kaplan, E., & Rodrik, D. (2000). "Did the Malaysian Capital Controls Work?" First Draft (Dec 2000), paper prepared for an NBER conference on Currency Crises. Harvard Kennedy School. [Published 2002 as NBER ch. — see companion note "Kaplan Rodrik 2003 Malaysia Capital Controls"; coefficients differ slightly between drafts.]

> NOTE ON THE FILE: this is the **Dec-2000 first draft** (48 pp). A revised/published version (NBER 2002, Edwards-Frankel volume) is the *separate* manifest entry processed alongside this one — the published version's point estimates were revised (e.g. IP baseline β −0.204 here → −0.151 published; γ +0.098 here → +0.052 published). Cite carefully.

## The question
Did Malaysia's Sept-1998 package (capital controls + RM3.80 peg + rate cuts + reflation) produce a *faster, better* recovery than the orthodox IMF route the neighbours took? The methodological core: what is the right counterfactual for Malaysia — "do nothing and recover with the region" (conventional DiD) or "go to the IMF as Korea/Thailand did" (time-shifted DiD)?

## Method & data
- Four crisis countries (Malaysia, Korea, Thailand, Indonesia), monthly + quarterly data, mostly 1993-2000 (some series 1989+). Data: IMF IFS, Emerging Markets Database (stocks), Malaysian Monthly Manufacturing Statistics (employment/wages).
- **Conventional DiD (eq. 1):** common post-Sep-1998 time dummy for all countries; γ on Malaysia×post is the control effect. Requires the (implausible) assumption that Malaysia would have recovered identically to Korea absent controls.
- **Time-shifted DiD (eq. 2/3):** the post-"treatment" dummy is *country-specific* — it switches on for the 12 months following each country's first IMF request (Thailand Jul-1997, Korea Nov-1997, Indonesia) or, for Malaysia, the Sep-1998 controls. β = effect of undergoing IMF-treatment-during-crisis; **γ = differential effect of Malaysian controls vs an IMF program.** ("Twin sisters catching a virus on different days" analogy.)
- Augmented regression adds country-specific monthly/quarterly + seasonal dummies, country time trends, and external controls Z (US interest rate, US inflation, US IP/GDP, and quarterly net regional financial flows) to net out the global conjuncture.
- **Financial-market-pressure index** (Eichengreen-Rose-Wyplosz style): weighted avg of log FX, log reserves (declines positive), interest rate; weights = inverse monthly SDs. Uses Malaysia's *offshore* ringgit rate (the relevant speculation gauge).

## Key findings (with numbers — first-draft estimates)
- **Crisis timing differed (the identifying fact):** pressure index peaked Thailand Sep-1997, Korea Jan-1998, **Malaysia Aug-1998** — Malaysia's index moved *opposite* to Korea/Thailand through 1998. Offshore ringgit deposits paid **20-40%** (vs ~11% onshore) just before controls. Malaysian reserves kept falling until Sep-1998 while Korea's rebounded early-1998.
- **Time-shifted DiD (vs Korea), industrial production:** Korea β = −0.204 (−20.4pp output-growth drop after IMF); Malaysia γ = **+0.098** → Malaysia's drop only 10.6pp (= 20.4−9.8). Both significant at 1%.
- **Other time-shifted γ (Malaysia better than Korea):** manufacturing employment +7.5%, real wages +12.9%, stock market **+30.2%**, interest rates −6.2pp (bigger cut), currency depreciation 27.1% smaller, reserves +14.9%, inflation +0.29%/month smaller (inflation insig). All others significant.
- **Quarterly (Table 4):** real GDP growth +13.7pp, private consumption +20.1pp, imports +28.9pp in Malaysia's favour.
- **Conventional DiD flips the sign:** Malaysia's growth −15pp vs Korea; stock market −26.3pp; interest rates +4.01pp — i.e. controls look harmful. The entire disagreement in the literature reduces to which counterfactual you accept.
- **External-environment control:** net outflow from 4 regional economies averaged $8.0bn in the 4 quarters after Korea's IMF entry vs only $1.7bn in the 4 quarters of Malaysian controls — and results survive controlling for this.
- **Robustness (Table 5):** dropping the 12 months *before* each treatment, output/employment/wage effects stay strong; stock prices & reserves turn insignificant.

## Mechanism
Two channels: (1) standard Keynesian demand reflation enabled by regained monetary/fiscal autonomy once controls + peg removed the speculative constraint; (2) — perhaps dominant — removal of *uncertainty* about the financial system and exchange rate, which had depressed confidence and (via precautionary saving) consumption. Controls shut the offshore-ringgit funding line for shorts, broke the 20-40% offshore-rate trap, and let onshore rates fall and reserves rebuild.

## -> Gravity application
- **L5 validation — this is primarily a METHODOLOGY paper for Gravity's backtest discipline.** The time-shifted-vs-conventional DiD result is a direct warning for the validation layer: *event alignment determines the sign of your estimated effect*. When Gravity event-studies a flow-driven policy break across countries (capital controls, index inclusion, IMF programs), it must **align on each country's own treatment date, not a common calendar date**, or it will systematically mis-sign the price consequence. Encode "time-shifted / event-time alignment" as the default for cross-country flow-event backtests (L5).
- **L2 regime-detector:** the ERW-style **financial-market-pressure index** (weighted log-FX + log-reserves-decline + rate, inverse-SD weights, using the *offshore* rate where it exists) is a ready-built, cheap regime/stress gauge Gravity can replicate per country as a risk-switch input (A5). The onshore-vs-offshore rate gap is itself a clean speculation/flow-pressure signal.
- **A1/A5 caveat:** confirms that a hard control regime *decouples* price from flow — reinforcing that detected-flow signals must be gated off during control episodes (a structural-break mask in any MYS backtest).

## Limitations & caveats
- Identification rests entirely on accepting the "IMF program" counterfactual and on adequately controlling the external environment — the authors openly invite the reader to "make up his or her mind." Not a clean natural experiment.
- N=4 countries, one treatment each; tiny cross-section, results lean heavily on the Korea comparison.
- γ captures the *whole* Sep-1998 package (controls + peg + rate cuts + reflation), not capital controls in isolation.
- First-draft numbers were subsequently revised downward in the 2002 published version (see companion note) — use the published coefficients for citation.
- Says nothing reliable about long-run DFI cost (admitted).

## Verdict
**Supporting (core for the validation layer).** Not a tradable-signal paper, but methodologically the most important of the Malaysia batch: it hands Gravity (1) the time-shifted/event-time alignment rule that protects cross-country flow-event backtests from sign errors, and (2) a reusable financial-pressure / onshore-offshore-spread regime gauge. Relevance 4.

**Category:** [[Backtest & Validation Index]]
**Related:** [[Feasibility Verdict]] · [[Alpha Engine]] · [[Country Dossiers]]
