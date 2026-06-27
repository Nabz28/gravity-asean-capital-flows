---
title: "Capital flows in Indonesia: challenges and policy responses"
authors: "Miranda S. Goeltom (Bank Indonesia)"
year: 2009
venue: "BIS Papers No 44, pp. 265-287"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [narrative, descriptive-statistics, policy-case-study, balance-of-payments]
alpha: [A1, A5, L1, L2]
markets: [IDN]
relevance: 3
pdf: "research/papers/bankindonesia_2009_capital_flows_bis44.pdf"
tags: [gravity/lit]
---

# Goeltom 2009 — Capital Flows in Indonesia (BIS 44)
> **One-line:** A Bank Indonesia insider history of Indonesia's capital-flow cycle from the 1989 liberalization through the 1997-98 crash (rupiah IDR 2,500→16,000/USD, GDP -13.7%, inflation 77.6%) to the 2002-07 portfolio-led recovery — documenting that short-term portfolio inflows, driven by the interest-rate differential and external push, are the volatile, reversal-prone segment that BI tries to manage with FX bands, NOP limits and rupiah-transfer controls.

## Citation
Goeltom, M. S. (2009). *Capital flows in Indonesia: challenges and policy responses.* In BIS Papers No 44, "Capital flows and emerging market economies" (pp. 265-287). Bank for International Settlements.

## The question
A descriptive central-bank case study (not an econometric paper): how did capital flows develop in Indonesia before, during and after the 1997-98 crisis; what *drove* them; what damage did volatile short-term flows do; and which policy instruments (monetary, FX-regime, offshore-borrowing, banking, FX-transaction controls) did Bank Indonesia deploy in response?

## Method & data
Narrative + descriptive balance-of-payments and macro statistics from Bank Indonesia, ~1980-2007, annual/quarterly. No regression model — graphs and tables of net capital flows by sector (government vs private) and instrument (FDI / portfolio / other investment), reserves, exchange rate, S-I gap, and pre-crisis macro indicators.

## Key findings (with numbers)
- **Flow regime shift:** financial account averaged a **+USD 4,886m/yr surplus 1980-96**, then a **-USD 5,017m/yr deficit 1997-2003**. Private capital came to dominate after the 1989-90 reforms, peaking at **net private inflow USD 8,247m in 2007**.
- **Push + pull drivers (explicitly listed):** *pull* = stable macro, strong growth, **high interest-rate differential**; *pull (policy)* = the 1970 free-FX regime, 1983/1988 banking deregulation, 99% foreign bank ownership (1989). *Push* = the early-1990s downtrend in international rates plus US/Japan/Europe recession pushing portfolio reallocation to EMs, and the rise of EM-investing mutual funds. This is a textbook push-pull decomposition from the recipient side.
- **Composition risk:** pre-crisis private external debt rose USD 64bn (1990) → **USD 110.2bn (48.5% of GDP) in 1996**; financial-sector foreign debt USD 6bn (1993) → 12.1bn (1995); ~60% of foreign debt was *unhedged* private offshore borrowing under an implicit FX guarantee (the managed-float band let the market predict the rupiah and removed the hedging incentive).
- **The reversal (1997-98):** Thai/Korean contagion → sudden stop. Capital-account surplus USD 11bn (1996) → 2.5bn (1997) → **-3.8bn deficit (1998)** → -4.6bn (1999). Rupiah **2,500 → 16,000/USD**; **GDP -13.7%** (1998); inflation 11.6% → **77.6%**; SBI/working-capital rates to ~70%.
- **Recovery (2002-07):** inflation back to ~5% (2003), capital account ~+USD 2.6bn/yr avg 2004-07, **dominated again by short-term portfolio inflows** — which BI flags as "highly susceptible to changes in sentiment."
- **Policy toolkit:** sterilization via SBIs + reserve-requirement (3%→5%, 1995-97); abandonment of the intervention band → **free float on 14 Aug 1997** (shifting FX risk onto foreigners); 2001 Regulation 3/3 banning unsupported rupiah transfers to non-residents and cutting the non-resident derivatives forward limit USD 5m → **3m**; NOP limits (20%→25%→30/20%); CAR raised to 8%; offshore-borrowing ceilings + queuing.

## Mechanism
Classic EM capital-flow cycle: external push (low global rates, EM reallocation) + domestic pull (rate differential, liberalization) draw in *short-term, unhedged, FX-mismatched* portfolio and bank flows; in a shallow market with an implicitly-guaranteed managed float, this builds currency/maturity mismatch; a confidence shock triggers a self-reinforcing sudden-stop and currency collapse. The policy response targets the *composition* (discourage short-term/speculative non-resident rupiah positions) more than the level.

## -> Gravity application
Feeds the **L2 regime-detector** and the **Indonesia Country Dossier** as institutional ground-truth on *how IDN flows behave and what the authorities do about them*:
- **A1 / A5 (flow-momentum, carry+risk-switch):** confirms the **interest-rate differential** as the dominant pull and the portfolio/short-term segment as the reversal-prone one — so Gravity's IDN flow-sensor should weight rate-differential and global-push (US-recession / global-rate) covariates, and its risk-switch should treat IDN portfolio inflows as carry-like and fragile.
- **L2 regime / risk overlay:** the documented intervention tools (free-float since 1997, NOP limits, the USD 3m non-resident derivatives cap, rupiah-transfer ban) are *known reaction-function constraints* — a flow-detection engine must expect BI sterilization and FX-transaction frictions to blunt the price consequence of detected flows, and must flag policy-action regimes (band abandonment, control tightening) as structural breaks.
- Mostly a **context/dossier input**, not a tradable signal — no coefficients to calibrate against.

## Limitations & caveats
- **Not an econometric study** — narrative + descriptive stats; zero estimated coefficients, t-stats or out-of-sample tests. No tradable signal can be derived directly.
- Author is a senior BI official → institutional/self-justifying framing of policy effectiveness; "relatively successful" claims are unquantified.
- Period ends ~2007/08; pre-GFC and pre-modern-EM-index-inclusion; data are low-frequency (annual/quarterly).
- Indonesia-specific; generalizes poorly.

## Verdict
**Supporting / peripheral.** Valuable as authoritative institutional context for the Indonesia Country Dossier and the L2 regime-detector — it nails the push-pull drivers, the short-term-portfolio fragility, and the central bank's reaction-function toolkit. But with no quantitative model it cannot calibrate any Gravity layer; use it to *constrain and contextualize* the IDN flow model, not to build it.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Research Foundation]] · [[Feasibility Verdict]]
