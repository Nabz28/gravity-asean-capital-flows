---
title: "A note on the effectiveness of intervention in the foreign exchange market: the case of the Philippines"
authors: "Diwa C. Guinigundo (Deputy Governor, Bangko Sentral ng Pilipinas)"
year: 2014
venue: "BIS Papers No. 73, pp. 263–272"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [EGARCH, GARCH, central-bank-reaction-function, descriptive-stats]
alpha: [A5, L2, L1]
markets: [PHL]
relevance: 3
pdf: "research/papers/bsp_2014_fx_intervention_note.pdf"
tags: [gravity/lit]
---

# Guinigundo 2014 — Effectiveness of BSP FX Intervention (Philippines)
> **One-line:** Using daily intervention data and an EGARCH(1,1) reaction-function/volatility model over 1 Dec 2005–31 Dec 2010, BSP **spot-market** intervention is the main (and effective) tool for containing *same-day* PHP/USD volatility (derivatives are secondary), BSP is sensitive to large ER swings but does **not** target a level over 30-/100-day horizons — and there is preliminary evidence that the *covert* nature of BSP spot intervention can itself *induce* additional volatility.

## Citation
Guinigundo, D. C. (2014). *A note on the effectiveness of intervention in the foreign exchange market: the case of the Philippines.* In BIS Papers No. 73, "Globalisation and the central banking community," pp. 263–272. Bank for International Settlements. JEL: E58, F31, G15.

## The question
Two questions: (1) What is the *extent* and *tactics* of daily BSP FX intervention (2005–2010) — spot vs derivatives, level-targeting vs volatility-smoothing? (2) Is intervention *effective* in controlling daily PHP/USD volatility? Effectiveness is measured by whether spot and forward intervention significantly and negatively move the daily return on the exchange rate.

## Method & data
- **Sample:** daily BSP intervention data, **1 Dec 2005 – 31 Dec 2010** (descriptive ER stats run 2005–2012).
- **Models:** two GARCH-family specifications adapted from Kim, Kortian & Sheen (2000):
  - An **EGARCH(1,1)** central-bank *reaction function* — intervention regressed on contemporaneous/lagged ER (Sₜ₋ᵢ), other-intervention term, and controls — to test what drives BSP to intervene.
  - A simpler GARCH for the *daily ER return* (Sₜ/Sₜ₋ᵢ) on a dummy vector (calendar/post-holiday), Spot intervention vector, Forwards/derivatives vector, and Z controls. The parameters of interest are β (Spot) and γ (Forwards): intervention is "effective" iff β and γ are **negative and significant**.
- **Data feature highlighted:** the daily series reflects *discretionary* USD purchases made with the explicit intention of reducing PHP volatility — a cleaner intervention proxy than monthly reserve changes.

## Key findings (with numbers)
- **Volatility fell post-GFC (Table 1, PHP/USD descriptive stats):** coefficient of variation dropped from **6.56% in 2008** to **1.21% in 2011** and **1.93% in 2012**; std dev from **2.91 (2008)** to **0.52 (2011)**. Mean PHP/USD strengthened from 55.10 (2005) to 42.25 (2012).
- **Spot market dominates:** participation in the spot market "remains the main method" to influence ER volatility; derivatives (forwards + FX swaps) are secondary — derivatives net gain US$39m in 9M-2012 vs US$914m in 9M-2011.
- **BSP reacts to large swings but does not level-target:** no evidence of targeting a particular ER level over 30-day or 100-day horizons; insufficient evidence that BSP leverages intervention to regional-currency moves.
- **Effectiveness:** spot intervention is effective in containing *same-day* volatility; if volatility persists, *higher-volume* or *sustained multi-day* intervention is significant in managing large fluctuations.
- **Covert-intervention caveat (important):** preliminary econometric evidence that the *secretive* manner of BSP spot intervention "appears to induce additional volatility" — market participants misperceive small interventions or believe BSP intervened when it did not, generating differential information sets.
- **Balance-sheet cost of leaning against appreciation:** BSP posted net losses of **P86.9bn (2007)**, **P59.0bn (2010)**, **P33.7bn (2011)**, P68.4bn (Jan–Sep 2012), driven mostly by FX revaluation losses (e.g. P113.7bn in 2007) — i.e. resisting PHP appreciation is expensive.
- **Sterilisation:** SDA balance rose from P49.7bn (Sep 2006) → P1.2tn (Dec 2010) → P1.8tn (Jan 2013); sterilisation of reserve inflows is significant and rose since 1986, though it *declined* between 1994–2001 and 2002–2010 under inflation targeting.

## Mechanism
BSP works through the **portfolio channel** (sterilised USD purchases shift the relative supply of PHP vs foreign assets, requiring a risk-premium adjustment — needs size relative to turnover) and the **signalling/coordination channel** (credible intervention anchors expectations and coordinates traders onto fundamentals). Because intervention is never pre-announced and is conducted covertly via conduit banks, asymmetric information can both amplify the intended effect (first-mover conduit banks, herding) and, perversely, *create* volatility when the market misreads BSP's footprint.

## -> Gravity application
Informs **L2 regime-detector** and the **A5 carry/risk-switch** overlay for PHP, and is a cautionary input for **L1 flow-sensor** design:
- **Reaction-function shape, not a tradable signal.** Like the Parcon-Santos/Bayangos papers, this calibrates how detected flow → blunted FX price. For Gravity: when L1 detects appreciation pressure from inflows, expect BSP *spot* USD buying that compresses *same-day* PHP volatility but does **not** cap the level beyond a few days — so the appreciation trend is tradable on a multi-day horizon even though intraday vol is suppressed.
- **Covert-intervention → noise warning.** The finding that secret intervention can *raise* volatility is a direct caveat for any PHP intraday order-flow signal: BSP's hidden footprint injects state-dependent noise. Treat PHP intraday vol spikes as partly intervention-induced, not pure information.
- **Cost-of-resistance regime variable.** BSP's large recurring FX losses (tens of billions of pesos/yr) cap how long it can lean against appreciation — a useful L2 state: heavy accumulated losses → reduced future intervention intensity → cleaner pass-through of detected inflows to PHP.

## Limitations & caveats
- **Reduced reporting of actual coefficients:** the note states signs/significance of β and γ qualitatively ("negative and significant", "further details available from the author") but does **not** print the point estimates or t-stats in the published text — quantitatively thinner than a full paper.
- Short horizon (effectiveness measured on *same-day* volatility only) — explicitly flagged by the author as a key caveat.
- Single country, 2005–2010 window; reaction function likely shifted post-2013 (taper tantrum) and post-2020.
- Author is the sitting Deputy Governor — institutional/self-assessment bias toward "intervention works."

## Verdict
**Supporting.** A useful PHP-specific complement to the Bayangos/Parcon-Santos GMM reaction-function notes: it confirms spot intervention as BSP's dominant, same-day-effective, non-level-targeting tool, and adds the valuable covert-intervention-creates-volatility caveat. Downgraded from core because the published note withholds the actual coefficient estimates and is short-horizon.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
