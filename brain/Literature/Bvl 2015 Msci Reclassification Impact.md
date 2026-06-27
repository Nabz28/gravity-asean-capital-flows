---
title: "Analysis of the Possible Impacts of a Reclassification of MSCI Peru from Emerging Market to Frontier, and Proposals to Reduce such Probability"
authors: "Alonso Segura Vasi, Julio Villavicencio Vásquez (PUCP), document prepared for the Lima Stock Exchange (BVL)"
year: 2019
venue: "BVL / Lima Stock Exchange commissioned study (PUCP)"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [event-study, Kalman-filter, factor-model, scenario-simulation]
alpha: [A4, A1, L1, L3]
markets: [PER]
relevance: 5
pdf: "research/papers/bvl_2015_msci_reclassification_impact.pdf"
tags: [gravity/lit]
---

# Segura & Villavicencio 2019 — MSCI Peru EM→Frontier Reclassification Impact
> **One-line:** A pure EM→Frontier downgrade of MSCI Peru would force ~USD 1.9bn of passive outflows (Credicorp alone ~USD 1.27bn) and the short-run abnormal drop runs −12% to −25% (Jordan/Argentina precedents), but reverts toward −4%→0% within 2–4 months — most of the damage is a one-time mechanical flow shock, not a permanent repricing.

## Citation
Segura Vasi, A. and Villavicencio Vásquez, J. (2019). *Analysis of the Possible Impacts of a Reclassification of MSCI Peru from Emerging Market to Frontier, and Proposals to Reduce such Probability.* Document prepared for the Lima Stock Exchange (BVL), Lima. (Manifest dates it "2015"; the version read is the August 2019 original.)

## The question
What happens to prices, flows and macro variables when a country is reclassified down the MSCI ladder (EM→Frontier), and how much of that impact is *already* discounted in prices before the formal event? Applied to the live threat that MSCI Peru loses a component (e.g. Southern Copper migrating to MSCI USA) and falls to Frontier.

## Method & data
- **Event-study** around three MSCI dates — consultation, announcement, effective — with a window of −5 to +5 days (consultation onward). Innovation vs prior literature: they study the *consultation* date, not just announcement/effective, to capture a "wake-up effect."
- **Factor model for required return:** r = rf + β1·ERP + β2·EMRP (+ β3·FMRP for frontier). Abnormal return RA = r − E[r]; market return proxied by S&P500, plus emerging and frontier premia. The Gordon/Justified P/E (P/E = b(1+g)/(r−g)) is used to translate a frontier-premium increase into a multiple change.
- **Kalman filter** estimates the *time-varying* sensitivity of MSCI Peru to the frontier risk factor (the "wake-up effect" dynamic), with 95% bands.
- Sample of MSCI reclassification events since 2006 (Table 3.1: Venezuela, Jordan, Pakistan, Argentina, Morocco, Greece, Ukraine, Bulgaria, Peru 2015, plus upgrades — Qatar, UAE, Pakistan, Argentina 2019, Saudi, China A, WAEMU). Clean comparators chosen: Jordan 2008 and Argentina 2009 downgrades (Pakistan/Morocco discarded as distorted).

## Key findings (with numbers)
- **Pre-consultation, Peru priced NO frontier risk.** Table 4.1 (1yr window to Aug 2015): frontier β = −0.004 (t≈0.089, not significant); emerging β = 0.366 (t=3.27); S&P β = 1.055 (t=8.80). The frontier factor only became significant *after* the 2015 consultation.
- **Wake-up effect is permanent-ish in sensitivity:** Kalman-filtered frontier β rose from ~0 to ~0.25–0.29 and stayed there even though MSCI ultimately kept Peru in EM. "Part of the damage is already done."
- **Comparator downgrades:** Jordan — frontier sensitivity 0.79 (t=10.4) at consultation, decaying to 0.44/0.52; cumulative abnormal return ~−12% at effective, recovering to −4.3% by 60 days. Argentina 2009 — −6.2% consultation→announcement, then a further ~−20%, hitting cumulative −25% at effective, recovering to consultation level in ~3 months. Pakistan's floor-rule shock → −50% index drop (an outlier).
- **Flow impact of a hypothetical Peru downgrade:** Peru weight in MSCI EM = 0.43%; ~USD 438bn passively tracks EM → ~USD 1.9bn passive outflow. By stock: Credicorp 0.3% weight → USD 1.27bn; Southern Copper → USD 252m; Buenaventura → USD 274m. Inflow into MSCI Frontier only partially offsets (Frontier ≈ 2% the size of EM; Peru would be ~11.56% of Frontier) → net exit. Active funds (>USD 1tn AUM) unmeasured.
- **Multiple-impact simulation (Gordon, Table 4.3):** baseline frontier premium 1.7%, g≈4%. If β goes 0.25→0.50, multiple falls −6.7%; β→0.70 (extreme) gives −11.5%; if frontier risk eliminated (β→0), +7.9% recovery.
- **Cross-sectional dispersion (the tradable signal):** liquid, globally-linked stocks already price frontier risk (Credicorp), while idiosyncratic local names do not (Inretail β_frontier = 0.04, n.s.; Alicorp 0.18, Ferreycorp 0.24, Volcan 0.46, all only sig. at 10%) → bigger reclassification impact expected in the *less* pre-priced names.
- **Macro decoupling:** as frontier sensitivity rose, Peru country risk (EMBI) *fell* — investors separate good macro fundamentals from a bad market-structure/liquidity story. Non-resident equity participation fell to near sample-minimum (still >1/3 of total) post-2015.

## Mechanism
Index reclassification is a **mechanical-flow event**: passive funds benchmarked to MSCI EM must sell on the effective date, and the price impact scales with index weight × tracked AUM. On top of the mechanical flow there is a **repricing channel** (Gordon): the market adds a frontier risk premium to the discount rate, compressing equilibrium P/E. The "wake-up/radar" (Merton) effect means the consultation itself — not just execution — moves sensitivity, because public fundamentals only get incorporated once an authoritative provider validates them. Short-run overreaction clusters around the execution date if passive funds dominate, around announcement if active funds dominate.

## -> Gravity application
This is a near-ideal **A4 (mechanical/index-rebalancing flows)** template, feeding **L1 flow-sensor** and **L3 signal-engine**:
- **Detect, don't forecast:** MSCI consultation/announcement/effective dates are *scheduled, observable* events. Gravity's L1 can pre-compute the deterministic passive-flow shock per country/stock = (index weight) × (tracked passive AUM), exactly as done here (Peru 0.43% × USD 438bn = USD 1.9bn). This is a detected flow with a known sign and date — trade the price consequence around effective date.
- **A1 (flow-momentum) handle:** the event-study abnormal-return path (sharp drop into effective, partial reversion over 2–4 months / 60 days) gives a tradeable, repeatable shape — short into the effective date, fade the overreaction afterward.
- **Cross-sectional overlay (A2):** the dispersion result (pre-priced liquid names vs un-priced idiosyncratic names) tells Gravity *which* stocks carry the residual flow risk — long/short within the affected market by "frontier-β already incorporated."
- **Kalman time-varying β** is directly portable to L2/L3: track each country's live sensitivity to a regime/frontier factor as a continuous state rather than a binary status.
- Calibration anchors for any IDX/EM rebalancing module: short-run impact −12% to −25%, reverting to −4%→0% within ~2–4 months; multiple sensitivity ≈ −6.7% per +0.25 frontier-β at a 1.7% premium.

## Limitations & caveats
- **No flow data** — the USD 1.9bn is "a very thick estimation" from weight × AUM; active flows are entirely unobserved. Gravity would face the same blind spot for active managers.
- Tiny comparator set (effectively Jordan + Argentina) and heavy idiosyncratic contamination ("each country has its own dynamic"), so the −4%→0% long-run number is fragile.
- Gordon multiple simulation is parameter-sensitive (g, premium assumed).
- Peru was ultimately *not* downgraded, so the headline scenario is counterfactual; the cleanest empirical content is the comparator events and the Kalman wake-up dynamic.
- Commissioned by BVL (the exchange itself) — directional incentive to argue "damage already done / structural reform matters more than MSCI."

## Verdict
**Core.** Directly operationalizes A4 mechanical-flow detection + A1 momentum-of-the-consequence, with concrete magnitudes, a portable factor/Kalman method, and an honest treatment of the detect-vs-forecast boundary. The single best item in this batch for the Gravity index-rebalancing layer.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
