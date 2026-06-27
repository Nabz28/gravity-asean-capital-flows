---
title: "The U.S. Treasury Premium"
authors: "Wenxin Du, Joanne Im, Jesse Schreger"
year: 2017
venue: "NBER Working Paper No. 23759 (later Journal of International Economics, 2018)"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [FX-swap-CIP-decomposition, panel-regression, fixed-effects, convenience-yield-measurement]
alpha: [A5, A3, L2, L3]
markets: [USA, JPN, DEU, GBR, CAN, AUS, CHE, global]
relevance: 4
pdf: "research/papers/du_2017_treasurypremium.pdf"
tags: [gravity/lit]
---

# Du, Im & Schreger 2017 — The U.S. Treasury Premium

> **One-line:** The "U.S. Treasury Premium" — the FX-swap-implied dollar-yield gap between G10 sovereigns and U.S. Treasuries — was **+21 bps (5yr) pre-GFC, spiked to +90 bps in the crisis, then collapsed to −8 bps post-GFC**; the decline is a *liquidity-convenience* loss (not credit or CIP), and a 1-log-point rise in U.S. debt/GDP cuts the premium ~0.72 bps — downward-sloping demand for safe-asset specialness.

## Citation
Du, W., Im, J. & Schreger, J. (2017). "The U.S. Treasury Premium." *NBER Working Paper No. 23759*, August 2017 (published *Journal of International Economics* 112, 2018). JEL E4, F30, G12, G15.

## The question
How "special" is the U.S. government as a borrower *relative to other near-default-free sovereigns* (not relative to U.S. agencies/corporates)? Quantify the convenience-yield differential between U.S. Treasuries and G10 government bonds by comparing their FX-swap-implied dollar yields, decompose it (credit / swap-market frictions / liquidity), and ask whether relative bond *supply* moves it — testing whether safe-asset demand curves slope down.

## Method & data
- **The measure (novel):** swap foreign sovereign yields into synthetic dollars via the fixed-for-fixed cross-currency swap (interest-rate swaps + cross-currency basis), then **U.S. Treasury Premium Φ_it = y_i − y_US − ρ_i/USD** (foreign synthetic-dollar yield minus the Treasury yield). Positive Φ ⇒ the U.S. pays *less* in real terms ⇒ Treasuries are more "special." This nets out currency risk, isolating within-currency government specialness.
- **Decomposition:** Φ ≈ τ (CIP deviation / swap-market mispricing) − l̂ (relative credit/default) + λ̂ (relative liquidity convenience). τ measured by the cross-currency basis; credit by sovereign CDS differentials; liquidity is the residual.
- **Sample:** 10 G10 countries vs. U.S. — Australia, Canada, Denmark, Germany, Japan, New Zealand, Norway, Sweden, Switzerland, UK. **Monthly, 2000–2016.** 3-month and 5-year horizons.
- **Supply regression:** Φ_it on log(debt/GDP)_US, log(debt/GDP)_i, plus controls (U.S. & foreign policy rates, VIX); levels and first-differences; with/without country FE. Debt = federal debt net of central-bank (QE) holdings / nominal GDP.

## Key findings (with numbers)
- **Level & cross-section:** 2000–2016 average premium **10 bps (5yr), 25 bps (3-month)**; country means range −26 to +61 bps (most negative vs. Australia/NZ; most positive vs. low-yielders).
- **The collapse (headline):** 5-yr premium **+21 bps pre-GFC → up to +90 bps during GFC → −8 bps post-GFC** (post-crisis mean), with a sharp inversion of the premium term structure. The 3-month premium: +20 bps pre-GFC → up to +280 bps in the GFC → back to +20 bps post-GFC (short end recovers, medium/long end does not).
- **Decomposition — it's liquidity, not credit or CIP:** pre-GFC, credit spreads and CIP deviations were both negligible, so the positive premium was *almost entirely* the liquidity-convenience component. Post-GFC, CIP deviations *and* the U.S.'s lower CDS would both *raise* the measured premium — yet it *fell*, so the secular decline is driven by a **loss of the residual liquidity/convenience premium** of Treasuries vs. other developed sovereigns.
- **Divergence from domestic safety measures:** the Refcorp-Treasury premium (Treasury specialness vs. domestic AAA agency debt) *rose* after the GFC while this cross-sovereign premium *fell* — Treasuries lost specialness vs. foreign sovereigns even as they gained it vs. domestic agencies.
- **Short-horizon validation:** the 3-month premium co-moves strongly with the U.S. GC-repo–Tbill spread (Nagel's liquidity proxy); higher *foreign* repo-Tbill spreads reduce the premium — confirming it captures *relative* Treasury-bill liquidity.
- **Supply effect (downward-sloping demand):** a 1-log-point rise in U.S. debt/GDP lowers the 5-yr premium **~0.72 bps** (coefficient −71.76***); a 1-log-point rise in *foreign* debt/GDP *raises* it ~0.29 bps (+29.06***). With country FE the foreign-debt effect vanishes (it was cross-country means); the U.S.-debt effect is robust (−51 to −75 across specs). VIX enters positively (+0.0139***) — flight-to-safety raises the premium. No significant supply effect at the 3-month horizon.

## Mechanism
Investors pay a convenience yield (forgo return) to hold the safest, most liquid bonds. Among near-default-free sovereigns, that "specialness" is a *relative* liquidity premium. When U.S. Treasuries are scarce (low debt/GDP) their convenience premium over foreign safe bonds is high; as U.S. supply rose post-GFC the relative premium fell — a downward-sloping demand curve for safe-asset liquidity. The crisis spike reflects an acute flight-to-Treasury-quality; the post-crisis erosion at medium/long maturities reflects intermediary balance-sheet constraints (the same friction that broke CIP) eroding the cross-border liquidity advantage.

## -> Gravity application
This is a **regime/risk-state and carry-leg input (A5, L2) and a cross-border safe-asset spillover signal (A3)** — not a flow-quantity paper, but the *price of safety* that flows chase.
1. **L2 regime detector / risk-switch:** the U.S. Treasury Premium is a clean, market-priced **flight-to-safety thermometer** — it spiked to +90 bps (5yr) / +280 bps (3m) precisely in the GFC and co-moves with VIX (+). Gravity can compute a live Φ from cross-currency swaps + sovereign yields as an L2 risk-on/risk-off gate that is *forward-looking about where flows will run* (toward the highest-convenience safe asset).
2. **A5 carry + risk-switch:** the synthetic-dollar-yield construction *is* the carry/hedged-return calculation. The premium decomposition (currency risk ρ vs. convenience Φ) tells Gravity how much of a sovereign carry trade is compensation for convenience differentials vs. pure currency risk — size carry positions on the residual, fade the convenience component.
3. **A3 spillover:** a rising relative *foreign* convenience yield (falling Φ) signals safe-asset demand rotating away from the U.S. toward that sovereign — a cross-border flow-direction signal between safe-bond nodes. The CIP-basis component is itself a tradable intermediary-constraint signal.
4. **L3 supply/issuance event input:** the −0.72 bps per log-point U.S. debt/GDP elasticity links a *fiscal/issuance shock* (Treasury supply) to the convenience premium — a mechanical/supply-side companion to the demand-side flow elasticities in Ahmed-Rebucci / Beltran. Heavy issuance erodes the premium; trade the spread compression.

## Limitations & caveats
- Measures a *price/premium*, not a *flow* — it tells you where safe-asset demand is concentrated, not the quantity moving; Gravity must pair it with a flow sensor.
- G10 advanced economies only; the interpretation (liquidity, not credit) relies on these sovereigns being near-default-free — does not transfer to EM where credit dominates (the identical construction is "local-currency credit spread" in EM, per Du-Schreger 2016).
- Post-GFC the measure is entangled with CIP deviations and negative swap spreads — two separate post-crisis anomalies that push in opposite directions and are not fully separately identified.
- Supply regressions: debt/GDP is total federal debt (not maturity-matched to the 5-yr premium); quarterly first-difference specs are noisy and lose significance; no supply effect at 3 months.
- Correlational; downward-sloping-demand inference is an interpretation, not a causal identification.

## Verdict
**Supporting** — peripheral to the core flow-detection engine but valuable for two specific layers: (a) a live, market-priced **flight-to-safety / risk-switch gate** for L2 (Φ spikes in crises, co-moves with VIX), and (b) the **carry decomposition** for A5 that separates currency risk from convenience yield in sovereign-bond trades. Its deepest lesson for Gravity: the thing flows chase is *relative liquidity/convenience*, it is **time-varying and can fully evaporate** (+21 → −8 bps), and it responds to *supply* — so the safe-asset "pull" is not a constant and must be modeled as a state variable, not a fixed parameter.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
