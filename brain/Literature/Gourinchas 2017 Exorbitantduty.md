---
title: "Exorbitant Privilege and Exorbitant Duty"
authors: "Pierre-Olivier Gourinchas, Hélène Rey, Nicolas Govillot"
year: 2017
venue: "Working Paper (CEPR / NBER SI 2017; Bank of Japan IMES Discussion Paper)"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [external-balance-sheet-construction, return-decomposition, VIX-regression, calibrated-GE-model]
alpha: [A5, A3, L2, L1]
markets: [USA, global]
relevance: 4
pdf: "research/papers/gourinchas_2017_exorbitantduty.pdf"
tags: [gravity/lit]
---

# Gourinchas, Rey & Govillot 2017 — Exorbitant Privilege and Exorbitant Duty

> **One-line:** The US earns a ~2% (1–3.1% across assumptions) annual excess return on its net external position in normal times ("exorbitant privilege"), but in global crises it pays it back as insurance — **a ~19% of GDP wealth transfer to the rest of the world in 2007Q4–2009Q1** — because it is long risky/foreign-currency assets and short safe dollar liabilities; the NFA position moves *inversely with the VIX*, and a shrinking hegemon mechanically lowers the world safe real rate.

## Citation
Gourinchas, P.-O., Rey, H. & Govillot, N. (2017). "Exorbitant Privilege and Exorbitant Duty." Working paper (first draft Aug 2010; this version Oct 25, 2017). Presented NBER Summer Institute 2017; circulated as Bank of Japan IMES Discussion Paper.

## The question
What is the US's role at the center of the International Monetary System, and what does it earn / owe for it? Document the "exorbitant privilege" (excess return of US external assets over liabilities) over 1952–2016 at market value, quantify its mirror image the "exorbitant duty" (wealth the US transfers to the world in crises), and build a model linking the hegemon's risk-bearing role to the real interest rate, the dollar, and flight-to-safety.

## Method & data
- **Data construction (the empirical backbone):** a hand-built **quarterly US external balance sheet at market value, 1952:1–2016:1**, disaggregated into portfolio equity, portfolio debt (split government vs. corporate), FDI, and bank credit, on both asset and liability sides. Initial positions anchored on the detailed **1941 Treasury Census of foreign-owned US assets and the 1943 Census of US-owned foreign assets** (wartime, hence precise); benchmarked to BEA IIP. Gold excluded (not a ROW liability). The BEA "other changes" residual is carefully allocated between flows and valuations — robustness across allocation rules.
- **Returns:** total excess return = (return on gross external assets) − (return on gross external liabilities), incorporating the **valuation channel** (capital gains/losses, FX), not just trade flows.
- **Exorbitant duty:** measure the crisis NFA collapse; regress the NFA position and valuation gains/losses on the **VIX (1986–2016, MSCI-US vol 1962–1986)**.
- **Model:** a two-country GE model — Home (US) has *lower* risk aversion (σ < σ*), complete markets, rare-disaster (Barro 2006) transitions normal→fragile→crisis, asymmetric country sizes, traded/non-traded goods. Calibrated.

## Key findings (with numbers)
- **Exorbitant privilege:** excess total return of US external assets over liabilities ≈ **2–3% per year, 1952–2016**; benchmark ~2.5%. Remarkably stable: ~2.6% (1952–1972) vs ~2.4% (1973–2016). Robust across "other changes" allocation: **3.1%** (all residual→valuations), 1.9% (all→flows), ~1% (FDI valuations shut down = lower bound). "Around 2% per annum" under all reasonable alternatives.
- **Balance-sheet structure ("global bank"):** liquid safe liabilities = 55–80% of total liabilities (government debt prominent); risky assets (equity + FDI) rose from ~40% (1952) to ~65% of total assets. Net portfolio-debt + bank-credit position reached ≈ **−53% of GDP by 2015Q4**; net equity+FDI position +5–10% of GDP (peak ~29% in tech bubble). Long risky, short safe — maturity/risk transformation like a bank.
- **Exorbitant duty (headline):** between **2007:4 and 2009:1 the US NFA fell ~19% of GDP** (~3%/quarter, unprecedented in the data) — a wealth transfer *to* the rest of the world. Equity assets fell ~19% of GDP. A second ~17%-of-GDP fall hit in the Eurozone crisis (2010Q4–2012Q2). The crisis return on the NFA position was a **valuation loss of ~13% of GDP**.
- **FX channel:** dollar appreciation accounts for **~31% of the total valuation effect** on the NFA between 2007Q4 and 2009Q1 (Gourinchas et al. 2012) — because ~two-thirds of external assets are in foreign currency while almost all liabilities are in dollars, a stronger dollar shrinks the dollar value of assets. Treasury bills/bonds did *not* collapse in value during the crisis while everything else did.
- **Systematic insurance, not a one-off:** the NFA/GDP position is **negatively correlated with the VIX** over 1962–2016 (stronger post-1990). In every stress episode — LTCM, 9/11, tech-bubble collapse, Lehman — the center country transfers wealth out; in calm times the ROW pays the insurance premium. The shock need not originate in the US.
- **Model results:** Home optimally holds a leveraged share σ*/(σ+σ*) > ½ of world equity and shorts the riskless asset (matches US IIP); NFA worsens in bad times (Home consumption falls more than output → trade balance improves); the **real safe rate falls as the hegemon shrinks** relative to the world (rising relative demand for insurance/safety) → a "New Triffin" confidence risk.

## Mechanism
The US is a global insurer: it has higher risk tolerance (or better risk technology), so it holds the world's risky assets and issues the world's safe assets (Treasuries, dollar liabilities). In normal times it is paid an insurance premium = the excess return (privilege). When a global crisis hits, risky assets crash, the dollar appreciates (flight-to-safety into Treasuries), and the value of US safe liabilities holds or rises while US risky foreign assets collapse — so the US NFA plunges and wealth flows to the ROW (duty). Privilege and duty are two sides of one insurance contract. The flight-to-safety into dollar/Treasuries during stress is the asset-price counterpart of the wealth transfer.

## -> Gravity application
This is the **macro/structural foundation for the safe-haven leg (A5) and the global risk-state regime (L2)** — it explains *why* flows run to US Treasuries/dollar in stress, which is the precondition for several other Gravity signals.
1. **L2 regime detector (core use):** the **NFA↔VIX inverse relationship is a structural law of motion for crisis flows** — when global volatility spikes, capital flees to dollar/Treasury safety, the dollar appreciates, and the US balance sheet absorbs the loss. Gravity's L2 risk-switch should treat a VIX spike as a high-confidence *flight-to-dollar/Treasury* signal, with predictable direction (into USD safe assets), regardless of shock origin. This validates VIX as the master risk gate and tells Gravity *where* the flow goes.
2. **A5 carry + risk-switch (the trade):** the privilege/duty structure *is* the carry-and-crash profile of the dollar/Treasury — collect the insurance premium (carry, exorbitant privilege) in calm regimes, expect the sharp reversal (duty) in stress. Size the safe-haven leg to be long USD/Treasuries into rising risk and harvest carry when risk is low; the ~2% privilege is the average compensation, the ~19%-of-GDP duty is the tail.
3. **A3 spillover / FX channel:** the asymmetric currency balance sheet (assets FX, liabilities USD) means **dollar moves mechanically redistribute global wealth** — a concrete cross-border valuation-spillover channel. A detected flight-to-dollar is simultaneously a US-NFA-down event and a ROW-wealth-up event; Gravity can use the dollar as the transmission node for risk-off spillovers.
4. **L1/structural prior — the slow trend:** the "vanishing hegemon → lower world real rate / rising net safe-asset issuance" result is a *secular* prior on the direction of safe-asset demand and yields; useful as a low-frequency drift term, not a tradable signal.

## Limitations & caveats
- **This is macro structure, not a tradable flow/return signal.** It explains the regime in which flows occur (why dollar/Treasury is the safe haven) but offers no high-frequency, asset-level alpha by itself. Gravity must pair it with the flow sensors and price-impact elasticities (Ahmed-Rebucci, Beltran).
- Annual/quarterly frequency; the "duty" magnitudes are realized ex-post crisis accounting (19% of GDP), not a forecast — by construction you only know the transfer after the crisis.
- Returns depend on the contested allocation of the BEA "other changes" residual (1–3.1% range) and on market-value estimates of FDI/illiquid positions.
- The model is a stylized calibration (assumed lower US risk aversion as a primitive), illustrative rather than estimated; the New-Triffin/declining-rate implications are theoretical.
- US-centric; the insurance role is assumed, microfounded only loosely (Maggiori 2011 for banking).

## Verdict
**Supporting (foundational-context)** — not a source of direct trading signals, but the structural "why" behind Gravity's most important regime variable: *why capital floods into the dollar and Treasuries in every global stress episode*, and why that flight-to-safety is systematic (NFA↔VIX) rather than incidental. For Gravity it nails down (a) the direction and inevitability of crisis flows for L2's risk-switch, and (b) the carry-and-crash payoff profile of the safe-haven leg (A5). Read alongside Du-Im-Schreger (the *price* of the convenience) and Ahmed-Rebucci/Beltran (the *quantity* impact), it completes the US-safe-asset picture: structure (here) → price (Du) → flow impact (Ahmed/Beltran).

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
