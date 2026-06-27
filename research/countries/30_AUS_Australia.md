# Australia (AUS) — Gravity Country Dossier

> **Role in Gravity:** Australia is a **developed-market anchor / PUSH-side and risk-barometer node**, not a flow-receiving emerging market. It matters to the algo in three distinct capacities: (1) the **AUD is a global risk/growth barometer and a high-yield carry *target* currency** (the canonical AUD/JPY carry leg) — so AUD moves are an *expression* of global risk appetite and cross-border flow, almost a real-time gauge of the same liquidity wave we trade in EMs; (2) Australia runs one of the **most foreign-owned government bond markets in the developed world (~60% non-resident)** plus ~40% foreign-owned equities, making it a clean laboratory for inbound portfolio-flow microstructure with unusually good official data; (3) it is a **fully open, freely convertible, deeply liquid market** — the foreigner-view section below is short precisely because there are essentially no frictions. Treat AUD, ACGB yields, and EWA as *confirming/risk-state instruments* rather than primary flow-capture targets.

---

## 1. Market structure (foreigner view)

**FX — AUD/USD.** Freely floating since December 1983, fully convertible, **no capital controls, no NDF market** (deliverable onshore/offshore are the same — there is no onshore/offshore split). AUD is the **~5th–6th most-traded currency globally** and AUD/USD is among the top traded pairs, despite Australia being only ~the 13th-largest economy — a structural over-representation that flags its role as a liquid *proxy* for global risk and commodity/China exposure. The RBA intervenes only rarely and transparently. AUD is a classic **commodity currency** (terms-of-trade driven) and a **carry-trade target** (historically high-yield vs JPY/CHF/USD), so it appreciates in risk-on / carry-on regimes and falls sharply in risk-off de-leveraging (VIX spikes).

**Equity — ASX.** Main index **S&P/ASX 200** (broad benchmark; All Ordinaries is the wider gauge). Total domestic market cap roughly **A$2.5–3 trillion (~US$1.8–2.1tn)**. **No foreign-ownership limits** on listed equities in general; inbound investment is screened only above thresholds by the **Foreign Investment Review Board (FIRB)** and only for control stakes / sensitive sectors (media, critical infrastructure, agricultural land) — *portfolio* (sub-control) flows are essentially unrestricted. **Foreign investors own ~40% of Australian listed equities** (largest single holder class, roughly level with domestic institutions): ~48% of non-financial stocks but only ~26% of financials (the Big Four banks are domestically held). Sector concentration: **Financials (Big Four banks) + Materials (BHP, Rio Tinto, CSL in healthcare)** dominate the index — so EWA / ASX 200 is effectively a leveraged bet on banks + iron ore + China demand.

**Government bonds — ACGB / AGS.** Issued by the **AOFM (Australian Office of Financial Management)**. Fully open to foreigners, no withholding friction of note for sovereign holders. **Index membership: FTSE World Government Bond Index (WGBI)** and other developed-market global aggregates (it is a *developed-market* bond, NOT in JPM GBI-EM, which is for emerging markets). **Non-resident holdings ~60% of AGS on issue** (down from a ~76% peak in 2012; ~65%+ on a free-float basis excluding RBA). On secondary turnover, ~62% of Treasury-Bond turnover is transacted with offshore counterparties. Domestic banks hold ~half of the domestic 40% (HQLA/LCR regulatory demand). One major caveat: ~two-thirds of AGS sit in nominee/custodial accounts, so *beneficial* ownership by country is imperfectly observed even by the AOFM.

**Domestic counterweight:** Australia's ~A$3.5tn+ **superannuation (pension) pool** (4th-largest globally) is a large, sticky domestic buyer — but with relatively low (~13%) domestic fixed-income allocation, which is part of *why* the bond market is so foreign-dependent.

---

## 2. Foreign-flow data sources

- **AOFM — AGS investor base / non-resident holdings.** The cleanest sovereign foreign-ownership series in the developed world. Publishes beneficial ownership by country, non-resident share, and the **AGS Investor Chart Pack** (updated each Budget/MYEFO). Hub: `https://www.aofm.gov.au/data-hub` ; investor-base note: `https://www.aofm.gov.au/investors/wholesale-investors/investor-insights/australian-government-securities-investor-base`
- **ABS — Balance of Payments & International Investment Position (IIP).** Quarterly portfolio investment flows (equity + debt), foreign liabilities/assets by instrument and partner region. **International Investment Position, Australia: Supplementary Statistics** gives foreign holdings of equities/bonds. `https://www.abs.gov.au/statistics/economy/international-trade/`
- **RBA Statistical Tables.** FX turnover, AUD TWI, bond yields, the official-sector / reserve context. `https://www.rba.gov.au/statistics/tables/`
- **ATO — Register of Foreign Ownership of Australian Assets.** Newer (2023+) statutory register of foreign-held assets (more FDI/real-asset oriented than portfolio, but a structural-ownership cross-check). `https://www.ato.gov.au/.../register-of-foreign-ownership-of-australian-assets`
- **ASX.** Market cap, index constituents, turnover. Australia does **not** publish a high-frequency exchange-side "foreign net-buy" tape the way Korea/Taiwan/Thailand do — there is no daily foreign net-buy series; foreign equity flow must be inferred from ABS BoP (quarterly) + EWA creation/redemption as a higher-frequency proxy.
- **US-listed single-country ETF proxy:** **EWA — iShares MSCI Australia ETF** (NYSE Arca, BlackRock, inception 1996, AUM ~US$1.2–1.5bn, ER 0.50%, tracks MSCI Australia ~85% free-float cap). The most usable **higher-frequency proxy for US-investor demand** for Australian equity beta (creations/redemptions, premium/discount, AUM, AUM-to-NAV). Heavy bank + materials weighting. Secondary FX-flavoured proxies: **FXA** (Invesco CurrencyShares Australian Dollar Trust).

---

## 3. Country-specific drivers

What empirically moves AUD / ACGB yields / ASX and the inbound flows behind them:

1. **Terms of trade / commodity prices (esp. iron ore, coal, LNG).** The single strongest long-run AUD determinant (RBA's own models). Commodity-price up-cycles → ToT up → AUD up and equity/materials inflows; a bulk-commodity bust does the reverse.
2. **China.** Australia's largest trading partner; Chinese growth/credit-impulse/property news is a first-order driver of AUD, materials equities, and the iron-ore complex. AUD is widely traded as a **liquid China-growth proxy**.
3. **Interest-rate differential vs the rest of the developed world (RBA cash rate vs Fed/ECB/BoJ).** Drives the carry attractiveness of AUD and the relative pull on ACGBs. Positive differential → carry-on inflows; compression → outflow / AUD weakness.
4. **Global risk appetite / VIX (the risk-barometer channel).** RBA research: global risk sentiment (proxied by VIX or global equity prices) explains much of *short-run* AUD moves. Risk-off / VIX spike → carry unwind → AUD falls hard, even with fundamentals unchanged. This is the channel that makes AUD informative for the whole Gravity book.
5. **US/global long-end yields & the global financial cycle.** ~60% foreign-owned bond market means ACGB yields are tightly coupled to US Treasuries and global duration demand; Australian financial conditions are substantially *imported* (RBA: "How Do Global Financial Conditions Affect Australia?").
6. **Bank-sector & housing health.** Index and EWA are bank-heavy; domestic credit/housing stress repels foreign equity buyers disproportionately.

**Algo implication:** AUD, the AU-vs-US 2y/10y differential, and EWA flows are best used as **risk-state and global-liquidity confirmers** — when the same liquidity wave that hits EM also lifts AUD and tightens ACGB-UST spreads, conviction on the broader flow signal rises; AUD breaking down on a VIX spike is an early de-risking flag for the whole book.

---

## 4. Key papers

> Lighter treatment per anchor-country brief. The most load-bearing references are the RBA discussion papers (open-access PDFs) establishing the ToT / rate-differential / risk-appetite drivers, plus the AUD-carry empirics.

1. **Why Does the Australian Dollar Move so Closely with the Terms of Trade?** — Gruen, D. & Kortian, T. — 1996 — *RBA Research Discussion Paper RDP 9601*. Link: https://ideas.repec.org/p/rba/rbardp/rdp9601.html — OA PDF: https://www.rba.gov.au/publications/rdp/1996/pdf/rdp9601.pdf (RBA, open). Relevance **5/5**. Findings: (a) the real AUD tracks the terms of trade unusually closely; (b) forward-looking financial markets price the ToT into the currency; (c) establishes the commodity-currency identity. *Why it matters:* anchors the ToT → AUD mapping our commodity/China-proxy signal relies on.

2. **Modelling the Australian Dollar** — Chapman, B., Jääskelä, J. & Smith, E. — 2015 — *RBA Research Discussion Paper RDP 2015-12*. Link: https://www.rba.gov.au/publications/rdp/2015/2015-12/ — OA PDF: https://www.rba.gov.au/publications/rdp/2015/pdf/rdp2015-12.pdf (RBA, open). Relevance **5/5**. Findings: (a) only ToT and rate-differentials hold consistently across model specs; (b) global risk sentiment matters for short-run moves; (c) provides the workhorse RBA empirical model. *Why it matters:* gives the exact decomposition (ToT + rate diff + risk) we use to read AUD as a flow/risk signal.

3. **Determinants of the Australian Dollar Over Recent Years** — Reserve Bank of Australia (Bulletin authors) — 2021 — *RBA Bulletin, March 2021*. Link: https://www.rba.gov.au/publications/bulletin/2021/mar/determinants-of-the-australian-dollar-over-recent-years.html — OA PDF: https://www.rba.gov.au/publications/bulletin/2021/mar/pdf/determinants-of-the-australian-dollar-over-recent-years.pdf (RBA, open). Relevance **4/5**. Findings: (a) ToT and rate-differentials are the medium/long-run anchors; (b) global risk sentiment / VIX dominates short-run; (c) updates the model into the post-GFC low-rate era. *Why it matters:* most current statement of the AUD driver set in plain form.

4. **Australian Dollar carry trades: Time-varying probabilities and determinants** — (authors per ScienceDirect record) — 2015 — *International Review of Financial Analysis* (vol. as listed). Link: https://www.sciencedirect.com/science/article/abs/pii/S1057521915000666 — **PAYWALLED (ScienceDirect)**. Relevance **5/5**. Findings: (a) models the time-varying probability the AUD is a carry-trade *target*; (b) carry attractiveness rises with the rate differential and falls with volatility/risk; (c) carry positioning crashes are state-dependent (VIX-driven unwinds). *Why it matters:* formalises the AUD-as-carry-target mechanism that converts global risk appetite into AUD flow — the core reason AUD is a Gravity risk-state instrument.

5. **Australian Capital Flows** — Reserve Bank of Australia (Bulletin authors) — 2017 — *RBA Bulletin, June 2017*. Link: https://www.rba.gov.au/publications/bulletin/2017/jun/3.html — OA PDF: https://www.rba.gov.au/publications/bulletin/2017/jun/pdf/bu-0617-3-australian-capital-flows.pdf (RBA, open). Relevance **5/5**. Findings: (a) decomposes Australia's gross/net portfolio inflows by instrument and sector; (b) documents the heavy non-resident bias in the AGS market; (c) links inflow composition to the current-account/funding structure. *Why it matters:* the cleanest official map of *what* foreign capital buys in Australia and through which channel.

6. **How Do Global Financial Conditions Affect Australia?** — Reserve Bank of Australia (Bulletin authors) — 2019 — *RBA Bulletin, December 2019*. Link: https://www.rba.gov.au/publications/bulletin/2019/dec/how-do-global-financial-conditions-affect-australia.html — OA PDF: https://www.rba.gov.au/publications/bulletin/2019/dec/pdf/how-do-global-financial-conditions-affect-australia.pdf (RBA, open). Relevance **4/5**. Findings: (a) Australian financial conditions are substantially imported via the global financial cycle; (b) ACGB yields co-move tightly with US/global long-end given the foreign-owned base; (c) global risk shocks transmit through AUD and bond spreads. *Why it matters:* quantifies the imported-conditions channel that makes ACGB-UST spreads a flow/liquidity read.

7. **Foreign ownership in Australian firms** — (authors per ScienceDirect record) — 2012 — *Journal of Multinational Financial Management* (per publisher record). Link: https://www.sciencedirect.com/science/article/abs/pii/S0275531912000475 — **PAYWALLED (ScienceDirect)**. Relevance **3/5**. Findings: (a) characterises which Australian firms attract foreign ownership (size, liquidity, disclosure); (b) sectoral skew toward resources/non-financials; (c) governance/transparency correlates of foreign holding. *Why it matters:* explains the cross-sectional pattern (materials > banks) that shapes how equity inflows hit the index and EWA.

8. **Ownership of Australian Equities and Corporate Bonds** — Black, S. & Kirkwood, J. (RBA) — 2010 — *RBA Bulletin, September 2010*. Link: https://www.rba.gov.au/publications/bulletin/2010/sep/4.html — OA (HTML, RBA). Relevance **4/5**. Findings: (a) foreign ownership of equities ~40%, the largest holder class; (b) ~48% of non-financials vs ~26% of financials foreign-held; (c) baseline for the ownership-structure facts in §1. *Why it matters:* the source for the foreign-ownership shares that frame Australia's inbound-flow sensitivity by sector.

---

## 5. ScienceDirect / paywalled queue

Fetch full text via institutional access; metadata above is sufficient for the dossier.

- **Australian Dollar carry trades: Time-varying probabilities and determinants** (2015), *Int. Review of Financial Analysis* — https://www.sciencedirect.com/science/article/abs/pii/S1057521915000666 — PAYWALLED (ScienceDirect). *Priority: HIGH — core carry-target mechanism.*
- **Foreign ownership in Australian firms** (2012), *J. Multinational Financial Management* — https://www.sciencedirect.com/science/article/abs/pii/S0275531912000475 — PAYWALLED (ScienceDirect). *Priority: MEDIUM — cross-sectional foreign-ownership drivers.*
- *(Cross-check)* **A Perspective on Modelling the Australian Real Trade Weighted Index Since the Float** — ResearchGate record: https://www.researchgate.net/publication/4751708 — request-PDF / possibly OA on author page. *Priority: LOW — supplementary to RDP 2015-12.*

> Note: All RBA Research Discussion Papers and Bulletin articles are **open-access** on rba.gov.au — no paywall. The two ScienceDirect items are the only genuinely paywalled references here, consistent with Australia's status as a well-documented developed market.
