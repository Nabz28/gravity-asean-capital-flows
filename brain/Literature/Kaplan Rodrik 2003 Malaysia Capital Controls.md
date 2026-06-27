---
title: "Did the Malaysian Capital Controls Work?"
authors: "Ethan Kaplan, Dani Rodrik"
year: 2002
venue: "In 'Preventing Currency Crises in Emerging Markets' (Edwards & Frankel eds.), NBER / University of Chicago Press, ch. 8 (pp. 393-440)"
type: literature-note
category: "Backtest & Validation Index"
methods: [difference-in-differences, time-shifted-DiD, event-study, financial-pressure-index, panel-regression]
alpha: [A1, A5, L2, L5]
markets: [MYS, KOR, THA, IDN]
relevance: 4
pdf: "research/papers/kaplan_rodrik_2003_malaysia_capital_controls.pdf"
tags: [gravity/lit]
---

# Kaplan & Rodrik 2002 — Did the Malaysian Capital Controls Work? (published NBER chapter)

> **One-line:** The peer-reviewed version of the time-shifted-DiD argument: aligning each country on its own crisis-response date, Malaysia's controls beat the IMF route on every margin — industrial-output drop **5.2pp smaller** than Korea's (γ=0.052**), manufacturing employment **+19.1pp**, real wages **+10.8pp**, stock market **+22.3pp**, interest rates **−3.9pp**, currency **18.5% less depreciation**, all significant; the *conventional* DiD (common calendar date) instead shows Malaysia's growth lagging **16.7pp** — same data, opposite conclusion.

## Citation
Kaplan, E., & Rodrik, D. (2002). "Did the Malaysian Capital Controls Work?" In S. Edwards & J. A. Frankel (eds.), *Preventing Currency Crises in Emerging Markets*, ch. 8, pp. 393-440. NBER / University of Chicago Press. (Conference Jan 2001; published Jan 2002.)

> NOTE ON THE FILE: this is the **published NBER chapter** (49 pp), the citable version of the Dec-2000 first draft processed as a separate batch entry ("Kaplan Rodrik 2001 Did Controls Work"). The argument and structure are identical; **point estimates were revised** — use *these* numbers for citation. Where the draft reported IP γ=+0.098 / stock +30.2%, the published values are γ=+0.052 / stock +22.3%.

## The question
Same as the draft: did Malaysia's Sept-1998 package (sweeping capital controls + RM3.80 peg + rate cuts + reflation) deliver a faster recovery than the orthodox IMF route, and what is the correct counterfactual — "recover with the region" (conventional DiD) vs "go to the IMF like the neighbours" (time-shifted DiD)?

## Method & data
- Four crisis economies (Malaysia, Korea, Thailand, Indonesia); monthly + quarterly data ~1993-2000; IMF IFS, Emerging Markets Database, Malaysian Monthly Manufacturing Statistics.
- Two estimators contrasted: **conventional DiD** (common post-Sep-1998 dummy — assumes Malaysia would have tracked Korea's recovery absent controls) vs **time-shifted DiD** (country-specific post-treatment dummy switched on for 12 months after each country's *own* IMF request / Malaysia's controls). γ = effect of Malaysian controls relative to an IMF program.
- Augmented spec (eq. 3): country-specific monthly/seasonal dummies + country time trends + external controls Z (US rates, US inflation, US IP/GDP, quarterly net regional flows). Cites corroborating evidence (Kaminsky-Schmukler 2000; Edison-Reinhart 2001) that controls lowered rates, stabilised FX, and cut comovement of Malaysian overnight rates with the region.
- Same ERW financial-market-pressure index using the offshore ringgit rate.

## Key findings (with numbers — published estimates, Table 8.3, monthly, vs Korea)
- **Industrial production:** Korea baseline β = **−0.151*** (−15.1pp); Malaysia γ = **+0.052** → Malaysia's drop only 9.9pp. Conventional DiD instead: Malaysia −16.7pp vs Korea (β_conv −0.167***, γ_conv +0.078**).
- **Manufacturing employment (log):** β −0.151***, γ **+0.191*** (Malaysia 19.1% better); conventional γ +0.184***.
- **Real wages (log):** β −0.279***, γ **+0.108*** (10.8% better); conventional γ +0.067**.
- **Other time-shifted differences in Malaysia's favour (all significant):** stock market **+22.3%**, interest rates **−3.9pp** (larger cut), currency depreciation **18.5% smaller**, inflation **1.8% smaller**.
- **Quarterly:** real GDP growth **+5.7pp**, private consumption **+8.6pp** in Malaysia's favour; larger reduction in government surplus (more expansionary fiscal) and faster turnaround in net financial inflows.
- **Conventional DiD reverses several signs** — most strikingly interest rates (Malaysia +4.9% relative *rise*) and inflation (+2.4% relative rise) — illustrating that the calendar-alignment choice produces the entire disagreement.
- **External control:** regional net outflow $8.0bn (4 quarters post-Korea-IMF) vs $1.7bn (4 quarters of Malaysian controls); results survive netting this out.

## Mechanism
Identical to the draft: (1) Keynesian demand reflation enabled by regained monetary/fiscal autonomy once the offshore-ringgit speculation channel was severed and the peg fixed; (2) removal of financial-system/exchange-rate *uncertainty*, reviving confidence and (via precautionary saving) consumption. The controls killed the offshore ringgit funding for currency shorts, broke the high-offshore-rate trap, allowed onshore rate cuts and reserve rebuilding without a black-market premium.

## -> Gravity application
- **L5 validation (citable methodology anchor).** This is the version Gravity should cite for the **event-time-alignment rule**: in any cross-country flow-event backtest (capital controls, index inclusion, IMF/sudden-stop episodes), align on each unit's *own* treatment date, never a common calendar date — the published Table 8.3 is the textbook demonstration that calendar alignment flips the estimated sign. Bake "time-shifted DiD / event-time" as the default cross-country event estimator in L5.
- **L2 regime-detector / A5:** the offshore-vs-onshore rate spread and the ERW pressure index (offshore-rate variant) are reusable per-country stress/flow-pressure gauges and risk-switch inputs.
- **A1/A5 structural-break caveat:** confirms (with significant magnitudes) that a hard control+peg regime decouples price from flow — gate detected-flow signals off and mask the Sep-1998 break in MYS backtests.
- Net: feeds the **Feasibility Verdict** / validation discipline more than any tradable signal.

## Limitations & caveats
- Identification hinges on accepting the IMF-program counterfactual and adequate external-environment control; authors again explicitly leave the choice to the reader.
- N=4, one treatment each — fragile cross-section, Korea-anchored.
- γ bundles the *entire* package (controls + peg + rate cuts + reflation), not controls alone.
- Robustness: in the 18-month / pre-window-dropped checks some γ (stock prices, reserves) lose significance, though output/employment/wages survive.
- Long-run DFI / external-finance cost left unresolved; firm-level distributional effects (cronyism) handled by the companion Johnson-Kochhar-Mitton-Tamirisa paper in this same batch.

## Verdict
**Supporting (core for validation).** The citable, peer-reviewed anchor for Gravity's most important cross-country-backtest rule (event-time alignment) plus a reusable regime/flow-pressure gauge. Near-duplicate of the first-draft note but with the authoritative published coefficients. Relevance 4.

**Category:** [[Backtest & Validation Index]]
**Related:** [[Feasibility Verdict]] · [[Alpha Engine]] · [[Country Dossiers]]
