# Poland (POL) — Gravity Country Dossier

> Scope: Poland-specific capital-flow microstructure and empirical literature only. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF/order-flow theory) lives in the global clusters and is deliberately not repeated here.
> Poland's defining feature for a flow-trader: it is the **largest, most liquid, freely convertible CEE market**, an **FTSE/STOXX Developed but MSCI Emerging** equity market (a genuine split-classification arbitrage), with a **deep, foreigner-accessible local-currency (PLN) government bond market** in the WGBI and (historically) GBI-EM. The zloty (PLN) is the most-traded EM currency in Europe and is routinely used as a **liquid CEE proxy hedge**, which makes it unusually sensitive to global risk (VIX), EUR, and CHF.

---

## 1. Market structure (foreigner view)

### FX — convertibility & regime
- **Fully convertible, free-floating** since **12 April 2000**. No capital controls of practical relevance to portfolio investors; Poland is an EU member (since 2004) bound by free movement of capital. No NDF necessity — the PLN trades freely **onshore and offshore (deliverable spot/forward/swap)**; an offshore NDF market exists but is thin and largely redundant because deliverable forwards are open to non-residents.
- **Central bank:** Narodowy Bank Polski (NBP). Floating regime; NBP has occasionally intervened verbally and (rarely) directly (e.g., late 2020 PLN-weakening interventions), but there is **no peg or band**. Policy rate (NBP reference rate) is the key carry anchor — 3.75% as of mid-2026 vs. cycle peak of 6.75% (2022–23).
- **Trading character:** PLN is **the most-traded emerging-market currency in Europe** and one of the most liquid EM currencies globally. Crucial for flow work: investors use the zloty as a **proxy/liquid hedge for the whole CEE region**, so PLN can move on Hungary/regional or global-risk news independent of Polish fundamentals. Highly sensitive to **VIX, EUR/USD, and CHF** (the legacy CHF-mortgage overhang adds a structural EUR/CHF beta).

### Equity — Warsaw Stock Exchange (GPW / Giełda Papierów Wartościowych)
- **Main index:** **WIG20** (20 largest/most liquid blue chips); broad index **WIG**; mid-cap **mWIG40**; **WIG30** also published. WIG20 is the futures/ETF-referenced benchmark.
- **Approx market cap:** domestic-company market cap on the order of **PLN ~1.2–1.5 trillion (~USD 300–400bn)**; total Main Market cap (incl. foreign listings) quoted up to **~PLN 2.5tn / ~USD 700bn** (Feb 2026, ~399 companies). WIG20 is dominated by state-influenced banks (PKO BP, Pekao), insurer PZU, energy/utilities (Orlen, PGE), and consumer (Dino, LPP, Allegro, CD Projekt).
- **Foreign-ownership limits:** **none generally** — full foreign access to listed equities. Sector-specific approval/screening exists for "strategic" companies (energy, defence, telecom — FDI screening law), but this does **not** bind ordinary portfolio investors.
- **Split index classification (the key structural fact):** **FTSE Russell upgraded Poland to Developed Market effective 24 Sep 2018** (first CEE country, first DM promotion in ~a decade); **STOXX** upgraded same week. **MSCI still classifies Poland as Emerging Market.** Result: Poland sits in **both** DM (FTSE/STOXX) and EM (MSCI) index families — it draws DM passive money *and* remains in EM benchmark/ETF baskets. This split is exploitable: EM-vs-DM rebalancing flows, MSCI-EM index events, and the EPOL ETF (MSCI-based) all transmit foreign flow into Warsaw.
- **Domestic investor base (matters for flow interpretation):** strong domestic institutions — **OFE** (open pension funds) and **PPK** (employee capital plans / auto-enrolment), plus a record retail base (~1.8m active brokerage accounts mid-2024). Foreign institutions are nonetheless the largest single trading bloc on the Main Market (historically ~half of equity turnover).

### Government bonds — local-currency (PLN) sovereign market
- **Issuer/manager:** Ministry of Finance (debt management); benchmark on-the-run series are **PS (5y), DS/WS (10y+), OK/WZ** etc. Auctions are open to foreign primary dealers; secondary trading on **Treasury BondSpot Poland (TBSP)** and OTC.
- **Foreign access:** **fully open** — no quota, no special account regime. Non-residents hold PLN bonds directly via global custodians (Euroclear-linked).
- **Index membership:** **FTSE World Government Bond Index (WGBI)** — Poland is a long-standing constituent (FTSE publishes a dedicated *FTSE Polish Government Bond Index*). Historically a **JPM GBI-EM Global Diversified** constituent as well (one of the larger EM-local weights); the FTSE *equity* DM upgrade did **not** move the bonds out of EM bond benchmarks — Polish PLN bonds remain a core **EM local-currency** allocation. So Polish govvies sit in **both DM (WGBI) and EM (GBI-EM) bond baskets**, mirroring the equity split.
- **Approx foreign-holding share:** foreign holdings of PLN-denominated central-government debt rose from **~13% (≈PLN 59bn, Mar 2009)** to a **peak of ~37% (≈PLN 207bn, ~2013)**, then **flat-to-declining in nominal terms** and falling as a share as the domestic banking sector and NBP absorbed issuance — to roughly the **~15–25% range** by the late-2010s/early-2020s. **Geographic mix shifted post-2014:** US and (some) European holders declined; **Asian holders (Japan especially) and foreign central banks rose**. This makes the foreign-holding *share* itself a tradeable signal — additions/reductions move the long end.

---

## 2. Foreign-flow data sources

**Equity — exchange-published foreign flow / turnover**
- **GPW (Warsaw Stock Exchange) statistics:** `https://www.gpw.pl/gpw-statistics` and Market Data `https://www.gpw.pl/market-data`. GPW publishes the periodic **"Investors on the WSE"** study splitting turnover by **foreign investors / domestic institutions / domestic individuals** (semi-annual). This is the cleanest published proxy for foreign equity participation share (historically foreigners ≈ half of Main Market turnover).
- **GPW Investor Relations presentations** (e.g., `https://www.gpw.pl/pub/GPW/files/PDF/RI/...`) reiterate the investor-structure split.

**Bonds — foreign-ownership series**
- **Ministry of Finance (Gov.pl) — Public Debt:** `https://www.gov.pl/web/finance/public-debt` — monthly **holding structure of Treasury securities by investor group** (incl. non-residents) and geographic breakdown of non-resident PLN-bond holdings. This is the authoritative monthly foreign-holding series.
- **NBP (Narodowy Bank Polski):** balance-of-payments / international investment position and portfolio-investment liabilities; `https://nbp.pl`. NBP also publishes the financial-account portfolio-flow data feeding BoP.
- **Statistics Poland (GUS) SDDS page:** `https://stat.gov.pl/en/databases/sdds/economic-and-financial-data-for-poland/` — IMF SDDS template incl. portfolio flows / IIP.
- **Treasury BondSpot Poland (TBSP):** `https://www.bondspot.pl/TBSPoland_instruments_en` — secondary govt-bond market data.

**Registered portfolio-flow / BoP**
- **NBP Balance of Payments** (monthly/quarterly) — portfolio investment (assets/liabilities) is the macro-level non-resident flow; combine with MoF holding structure for the security-level view.

**US-listed single-country ETF (the daily foreign-flow proxy)**
- **iShares MSCI Poland ETF — ticker `EPOL`** (NYSE Arca; iShares/BlackRock; launched **2010**; expense ratio 0.59%; ~44 holdings, top-10 ≈ 67%). EPOL **creation/redemption + premium/discount + AUM** is the highest-frequency, real-time foreign (US$) flow signal into Polish equities and is a primary input for a flow algo.
- UCITS-wrapped MSCI Poland and WIG20 ETFs also exist for European money (e.g., Lyxor/Amundi MSCI Poland; iShares MSCI Poland UCITS; Expat Poland WIG20 UCITS), but **EPOL is the cleanest US-flow gauge**.

---

## 3. Country-specific drivers

What empirically moves Polish foreign flows / PLN / yields / equities:

1. **Global risk / VIX & EUR beta (dominant for PLN).** The zloty's role as a **liquid CEE proxy hedge** makes it one of the most VIX-sensitive EM currencies; PLN weakens on risk-off and on EUR/USD weakness. Empirically VIX hits PLN and HUF hardest among Visegrád currencies.
2. **EUR and CHF.** PLN co-moves tightly with EUR (Poland's trade/financial anchor, though *not* in the euro) and carries a structural **CHF beta** from the legacy Swiss-franc mortgage stock and litigation overhang.
3. **Economic policy uncertainty (EPU) / politics.** Rising Polish EPU → PLN depreciation vs EUR/USD/CHF; domestic political risk (EU rule-of-law disputes, fiscal/election cycles) is a recurring flow driver.
4. **NBP rate / carry & rate differential vs ECB.** Interest-rate differential anchors carry demand into PLN bonds and the currency; rate-hike/cut surprises move both yields and FX.
5. **Foreign-holding share of PLN bonds.** Changes in the **non-resident bond share** move the long end (consistent with the EM-wide finding that higher foreign participation lowers yields). Index-driven additions (WGBI/GBI-EM rebalances) are mechanical demand.
6. **US macro & Fed.** Warsaw equities and PLN react intraday to **US macro announcements** and Fed policy via the global-risk and EM-flow channel (CEE markets have high US/DM linkage post-EU-accession).
7. **Index-classification flows.** The **FTSE/STOXX-DM vs MSCI-EM split** means Poland receives both DM passive inflows and EM benchmark flows; MSCI-EM rebalances and EPOL creations are direct foreign-flow events.
8. **Domestic flow offset.** Heavy domestic institutional (OFE/PPK) and retail bases can absorb/amplify foreign moves — foreign net-selling can be cushioned by PPK inflows, muting the price impact relative to thinner EMs.

---

## 4. Key papers

> Mix of Poland-specific empirical work plus the small set of EM-local-bond papers in which Poland is a core/identified panel member (kept only where directly load-bearing for Poland flows).

1. **The evolution of the Polish government bond market** — Bartkiewicz, P. (2021), *Public Sector Economics* 45(2), pp. 175–219. Link: https://www.pse-journal.hr/en/archive/the-evolution-of-the-polish-government-bond-market_6736/ — OA PDF: https://hrcak.srce.hr/file/368239 — **Relevance 5/5.** Findings: (a) foreign holdings of PLN debt rose ~13%→~37% (PLN 59bn→207bn, 2009–2013) then flattened nominally and fell as a share; (b) post-2014 geographic shift away from US/Europe toward **Japanese investors and foreign central banks**; (c) domestic banks + NBP increasingly absorb issuance. *Why it matters:* the single best account of who holds Polish govvies and how the **non-resident share** evolved — the core bond-flow state variable for our algo.

2. **Together we invest? Individual and institutional investors' trading behaviour in Poland** — Goetzmann, W.N. & Massa, M. (2008/2009), *International Review of Financial Analysis* 18(4), pp. 171–183. Link: https://www.sciencedirect.com/science/article/abs/pii/S1057521909000106 — PAYWALLED (ScienceDirect). **Relevance 4/5.** Findings: exploits WSE's dual quotation systems to separate **individual vs institutional** order flow; individuals herd in downswings; expansionary policy and **rising foreign portfolio investment raise herding**. *Why it matters:* establishes that foreign-flow surges mechanically amplify herding/price impact on the WSE — directly relevant to sizing the price consequence of a flow signal.

3. **Emerging market local currency bond yields and foreign holdings — a fortune or misfortune?** — Ebeke, C. & Lu, Y. (2015), *Journal of International Money and Finance* 59, pp. 203–219 (IMF WP 14/29, 2014). Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560615001217 — OA WP PDF: https://www.imf.org/external/pubs/ft/wp/2014/wp1429.pdf — **Relevance 4/5.** Findings: higher foreign holdings **lower** EM local yields but **raise yield volatility / sudden-stop risk**; Poland is in the EM panel. *Why it matters:* quantifies the bond-flow→yield mapping and the fragility (vol) cost — central to trading the Polish long end on flow.

4. **Foreign participation in emerging markets' local currency bond markets** — Peiris, S.J. (2010), IMF Working Paper 10/88 (later *Emerging Markets Finance & Trade*). Link: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1586677 — OA PDF: https://www.imf.org/external/pubs/ft/wp/2010/wp1088.pdf — **Relevance 4/5.** Findings: a 10pp rise in foreign share of an EM government-bond market lowers long yields by ~70–90 bps; lowers yields without clearly raising volatility in the sample. *Why it matters:* the canonical elasticity for translating Polish foreign-bond-share changes into yield moves.

5. **The impact of US macroeconomic news on the Polish stock market** — Będowska-Sójka, B. (2015), *Central European Journal of Operations Research* 23(3). Link: https://link.springer.com/article/10.1007/s10100-014-0343-x — PAYWALLED (Springer). **Relevance 4/5.** Findings: intraday WSE index returns react significantly to **US macro announcements**; CEE markets inherit DM/US shocks. *Why it matters:* confirms the US-news → Warsaw transmission channel that drives high-frequency foreign-flow-linked moves.

6. **Impact of uncertainty on Hungarian, Czech and Polish currencies** — (Visegrád FX uncertainty study, 2022), ResearchGate. Link: https://www.researchgate.net/publication/365956624_IMPACT_OF_UNCERTAINTY_ON_HUNGARIAN_CZECH_AND_POLISH_CURRENCIES — partial OA (RG). **Relevance 4/5.** Findings: **VIX** significantly weakens PLN and HUF (more than CZK); global uncertainty is a first-order driver of the zloty. *Why it matters:* gives the risk-off → PLN beta that should sit in the FX leg of the Gravity model.

7. **Economic policy uncertainty in Poland and the zloty** (EPU-Poland) — Bernoth/related EPU-Poland work hosted at policyuncertainty.com. Link/OA PDF: https://www.policyuncertainty.com/media/EPU_Poland.pdf — **Relevance 4/5.** Findings: rising Polish EPU → PLN depreciation vs EUR, USD and CHF; EPU is a measurable flow/FX driver. *Why it matters:* a constructible Poland-specific sentiment input for the FX leg.

8. **Exchange market pressure and domestic credit: evidence from Poland** — (EMP-Poland study), ResearchGate. Link: https://www.researchgate.net/publication/242464151_Exchange_market_pressure_and_domestic_credit_evidence_from_Poland — partial OA. **Relevance 3/5.** Findings: domestic credit/money-multiplier growth raises exchange-market pressure; **foreign capital inflow and euro-area money supply** are external EMP drivers for Poland/new EU members. *Why it matters:* links foreign inflow to a measurable pressure index on the zloty.

9. **The role of the exchange rate in monetary policy in Poland** — NBP/BIS (BIS Papers No. 57t). OA PDF: https://www.bis.org/publ/bppdf/bispap57t.pdf — **Relevance 3/5.** Findings: NBP's float, the FX pass-through channel, and how capital mobility forced the 2000 float. *Why it matters:* institutional grounding for the PLN regime and intervention reaction function.

10. **Global risk factors and stock returns in CEE / emerging Europe** — *Prague Economic Papers* (2019) 28(4). OA PDF: http://pep.vse.cz/pdfs/pep/2019/04/02.pdf — **Relevance 3/5.** Findings: US VIX shocks transmit negatively to emerging-European equity returns (incl. Poland) at the tails. *Why it matters:* the equity-leg analogue of the VIX→PLN channel.

11. **Key changes in the Polish financial system / Polish market structure** — BIS Papers No. 148 (NBP contribution). OA PDF: https://www.bis.org/publ/bppdf/bispap148_r.pdf — **Relevance 3/5.** Findings: recent structural evolution of Polish banking, bond and FX markets, including non-resident roles. *Why it matters:* up-to-date official market-structure reference for the bond/FX plumbing.

12. **Monetary policy transmission mechanism in Poland** — NBP Working Paper No. 365. OA PDF: https://static.nbp.pl/publikacje/materialy-i-studia/365_en.pdf — **Relevance 3/5.** Findings: detailed mapping of how NBP rate changes propagate to FX, yields and credit. *Why it matters:* the rate→FX/yield links that mediate carry-driven foreign flow.

13. **How have the ECB's monetary policies been affecting financial markets in CEE-3 countries?** — (CEE-3 ECB spillover study). OA: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7709097/ — **Relevance 3/5.** Findings: non-standard ECB measures (sovereign-debt purchases) strongly move Polish/CEE-3 bond and FX markets. *Why it matters:* identifies the ECB (not just Fed) as a key external driver of Polish foreign-flow conditions — Poland's EUR anchor.

14. **Corporate drivers of market liquidity on the Warsaw Stock Exchange** — Bȩdowska-Sójka, B. (2013), *Bankers, Markets & Investors* / ScienceDirect. Link: https://www.sciencedirect.com/science/article/abs/pii/S2110701713600268 — PAYWALLED. **Relevance 3/5.** Findings: firm-level determinants of WSE liquidity (free float, ownership, size). *Why it matters:* liquidity conditions the price impact of a given foreign flow — important for execution/sizing.

15. **Foreign investor flows and sovereign bond yields in advanced economies** — Arslanalp, S. & Poghosyan, T. (2014), IMF WP 14/27 (later *J. of Banking & Finance*-adjacent). OA PDF: https://www.imf.org/-/media/websites/imf/imported-full-text-pdf/external/pubs/ft/wp/2014/_wp1427.pdf — **Relevance 3/5.** Findings: a higher foreign-held share lowers 10y yields by ~6.5–10.4 bps per unit; framework applicable now that Poland straddles DM/EM index families. *Why it matters:* DM-side elasticity that brackets the Polish bond-flow→yield effect alongside the EM (Peiris/Ebeke) estimates.

---

## 5. ScienceDirect / paywalled queue

Fetch via institutional access / ScienceDirect / publisher; only abstracts seen so far.

- Goetzmann & Massa, **"Together we invest? Individual and institutional investors' trading behaviour in Poland,"** *International Review of Financial Analysis* 18(4) 2009 — https://www.sciencedirect.com/science/article/abs/pii/S1057521909000106 (ScienceDirect, paywalled). **Top priority** — dual-quote individual/institutional + foreign-flow herding.
- Ebeke & Lu, **"Emerging market local currency bond yields and foreign holdings — a fortune or misfortune?"** *JIMF* 59 (2015) — https://www.sciencedirect.com/science/article/abs/pii/S0261560615001217 (paywalled; OA IMF WP 14/29 available above).
- Będowska-Sójka, **"The impact of US macroeconomic news on the Polish stock market,"** *CEJOR* 23(3) 2015 — https://link.springer.com/article/10.1007/s10100-014-0343-x (Springer, paywalled).
- Będowska-Sójka, **"Corporate drivers of market liquidity on the Warsaw Stock Exchange"** — https://www.sciencedirect.com/science/article/abs/pii/S2110701713600268 (paywalled).
- **"Foreign participation in local currency government bond markets in emerging Asia: benefits and pitfalls to market stability,"** *JIMF* (2022) — https://www.sciencedirect.com/science/article/abs/pii/S0261560622001024 (paywalled; methodologically transferable to Poland's non-resident bond share).
- **"Trading on the Warsaw Stock Exchange — from reopening in 1991–2000"** — https://www.sciencedirect.com/science/article/abs/pii/S1061951804000175 (paywalled; historical microstructure).

### Data-pull TODO (not papers)
- GPW **"Investors on the WSE"** semi-annual report (foreign vs domestic turnover share) — gpw.pl/gpw-statistics.
- MoF monthly **Treasury-securities holding structure by investor group** incl. non-residents + geography — gov.pl/web/finance/public-debt.
- NBP **BoP portfolio-investment** series + IIP — nbp.pl.
- **EPOL** daily AUM / shares-outstanding / premium-discount — iShares/BlackRock.
