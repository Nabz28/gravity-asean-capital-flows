# Malaysia (MYS) — Gravity Country Dossier

*Scope: Malaysia-only capital-flow microstructure + country-specific empirical literature. Global/methodology canon (push-pull surveys, Diebold-Yilmaz, carry, ETF/order-flow theory) lives in the global clusters — not repeated here.*

---

## 1. Market structure (foreigner view)

**FX regime & convertibility — THE defining Malaysia feature.** The ringgit (MYR) is a **non-internationalised, managed-float currency**. This is the single most important market-structure fact for Gravity: unlike most EM peers, Malaysia *deliberately suppresses the offshore deliverable and NDF market for its own currency*.
- **No legal offshore ringgit / NDF.** BNM does not recognise offshore ringgit trading. Since **November 2016**, Malaysian licensed banks (and onshore Appointed Overseas Banks) must attest they do **not facilitate ringgit NDF transactions**; BNM explicitly prohibits facilitation of NDF-related transactions. Effect: the deliverable FX market is forced **onshore**.
- **But the offshore NDF market still exists and is large.** Industry estimates put offshore ringgit NDF average daily volume around **US$12.8bn vs ~US$8.1bn onshore** — i.e. price discovery partly leaks offshore despite the ban. For Gravity this means: (a) onshore USD/MYR spot is a *managed/filtered* signal, (b) the **offshore NDF curve (1M, 3M, 12M NDF points / implied yields)** is the cleaner real-time read on foreign pressure, and (c) NDF–onshore basis is itself a flow-stress indicator.
- **Historical anchor:** the **September 1998 capital controls** (12-month repatriation hold on portfolio funds; ringgit de-internationalised; USD peg at 3.80) are the doctrinal origin of today's non-internationalisation policy. Controls were lifted/relaxed 1999–2005; peg removed July 2005 → managed float. Foreigners today face **no exit controls** ("free to come and go") — the restriction is on *currency internationalisation*, not on *repatriation*.

**Equity market.**
- **Exchange:** Bursa Malaysia (formerly Kuala Lumpur Stock Exchange, KLSE). **Main index: FBM KLCI** (FTSE Bursa Malaysia KLCI, 30 stocks). Total market cap roughly **RM1.8–2.0 trillion (~US$400bn)**.
- **Foreign ownership:** *no blanket foreign-ownership cap on listed equities* (sector-specific limits exist for banks, telcos, strategic sectors via FIC/sector regulators, but the broad market is open). Foreigners hold roughly **19–20% of total market cap** (≈RM370bn at end-Feb 2025) — historically low; the marginal price-setters at the index level. Domestic state-backed funds (EPF, PNB/ASB, KWAP, Khazanah, LTAT) are the **structural counter-party** that absorbs foreign selling — a defining microstructure feature (see Liew-Lim-Goh 2018).
- MSCI Malaysia / FTSE: Malaysia is a standard **MSCI Emerging Markets** and **FTSE EM** constituent. Sole **US-listed single-country ETF: iShares MSCI Malaysia ETF, ticker `EWM`** (NYSE Arca, launched 1996, ER 0.50%, ~99.6% Malaysian equity) — usable as a real-time foreign-sentiment / premium-discount proxy.

**Government bond market.**
- Instruments: **MGS** (Malaysian Government Securities, conventional) and **MGII / GII** (Government Investment Issues, sukuk/Islamic). Market ≈ **RM2.2tn** (incl. corporate); govt segment is the foreign-flow channel.
- **Foreign access: fully open**, no quota; settlement via standard custody. **Index membership is the key flow driver:** Malaysia is in **FTSE World Government Bond Index (WGBI) since July 2007** (the only ASEAN member historically), **J.P. Morgan GBI-EM**, **Bloomberg Global Aggregate**, and **Markit iBoxx ALBI**. WGBI/GBI-EM index-tracking flows are mechanical and benchmark-driven → a clean push-channel.
- **Foreign holding share of govt bonds ≈ 22–25%** (historically peaked ~32% pre-2015; ~22% recently). Non-resident composition skews to **central banks/govts (~33%), asset managers (~32%), pension funds (~17%)** — note benchmark-tracked asset managers (the procyclical, risk-sensitive cohort) are ~1/3 and shrinking, which dampens (but does not remove) sensitivity to global risk/yield shifts.

---

## 2. Foreign-flow data sources

**Equity foreign flows (highest-frequency, best signal):**
- **Bursa Malaysia foreign net buy/sell** — the exchange publishes investor-participation breakdown (foreign vs local institution vs local retail) at trade level. As of **6 April 2026**, Bursa enhanced investor-trade data (nominee accounts reclassified retail/institutional by beneficial ownership). Source: Bursa Malaysia *Market Statistics* → `https://www.bursamalaysia.com/market_information/market_statistic/securities`.
- **Foreign shareholding series:** `https://bursa.listedcompany.com/foreign_shareholding.html` (monthly % of market cap held by foreigners).
- **Weekly fund-flow commentary (de-facto market standard):** **MIDF Amanah** weekly Fund Flow report (foreign net, by sector) — aggregated by The Edge Malaysia `https://theedgemalaysia.com/flash-categories/fund-flow`. Daily/weekly foreign net in RM, with sector decomposition.
- **isaham.my Foreign Funds Money Flow chart** `https://www.isaham.my/foreign-funds` (visualised foreign net flow, retail-accessible).

**Bond foreign holdings:**
- **Bank Negara Malaysia (BNM)** — monthly non-resident holdings of MGS/MGII. BNM Data Download `https://www.bnm.gov.my/data-download`; bond market portal `https://www.bnm.gov.my/financialmarkets/bondmarket`; FMIP/bondinfo `https://bondinfo.bnm.gov.my/`. BNM is the official compiler of the **CPIS** (Coordinated Portfolio Investment Survey).

**Balance-of-payments / registered portfolio flows:**
- **Department of Statistics Malaysia (DOSM)** is official compiler of BOP/IIP — `https://open.dosm.gov.my/dashboard/balance-of-payments`. Quarterly portfolio-investment financial account; BPM6/SDDS-aligned, published ~7 weeks after quarter-end.
- **Securities Commission Malaysia (SC)** — *Capital Market Stability Review* (annual) carries flow/holding analytics.

**US-listed ETF proxy:** `EWM` (iShares MSCI Malaysia) — daily NAV, shares-outstanding (creation/redemption = foreign demand proxy), premium/discount, US-hours flow signal.

---

## 3. Country-specific drivers

What empirically moves Malaysian foreign flows / MYR / yields / equities (Malaysia-specific, beyond the generic global risk-on/off):

1. **Bond-index mechanics dominate the fixed-income channel.** WGBI/GBI-EM inclusion (2007) and any *review/exclusion threat* drives large mechanical flows. The **2019 FTSE Russell WGBI watch-list episode** (market-accessibility concerns over onshore-FX liquidity, a direct consequence of the NDF ban) was a genuine outflow trigger — index-policy risk is a Malaysia-specific tail.
2. **US-rate / Fed channel via bond foreigners.** High foreign share of MGS makes the long end and MYR sensitive to UST yields and the USD. The **2013 taper tantrum** hit Malaysia hard precisely because of high foreign bond exposure — a recurring template.
3. **Oil & commodities.** Malaysia is a **net energy/LNG exporter** and a major palm-oil producer; ringgit and the current account co-move with **Brent crude and CPO prices**. Petronas dividends and energy terms-of-trade are a structural MYR driver distinct from pure portfolio flow.
4. **Domestic state-fund liquidity backstop.** EPF/PNB/KWAP/Khazanah systematically *buy when foreigners sell* — this is the defining flow asymmetry. It cushions price impact of foreign outflows but means foreign net-flow → return relationships are **state-dependent / nonlinear** (strong in crisis, muted in calm).
5. **Political / governance shocks.** 1MDB scandal, the 2018 GE14 power transition, and recurring government instability (2020–22 "Sheraton Move" era) produced idiosyncratic foreign-flow and MYR moves uncorrelated with global EM beta.
6. **Onshore-FX-liquidity friction from the NDF ban itself.** The non-internationalisation policy reduces hedging flexibility for real-money foreigners → episodic widening of the **NDF–onshore basis** is both a *symptom* and an *amplifier* of foreign pressure.
7. **Crisis-state herding.** Foreign investors herd and react faster than locals specifically *during locally-rooted crises* (Asian crisis pattern), but behaved like locals in the GFC — regime-dependence is empirically documented (Goh et al. 2019).

---

## 4. Key papers

1. **Did the Malaysian Capital Controls Work?** — Kaplan, E. & Rodrik, D. (2001/2003), in *Preventing Currency Crises in Emerging Markets* (NBER, eds. Edwards & Frankel). Link: https://www.nber.org/system/files/chapters/c10640/c10640.pdf · OA PDF: https://users.nber.org/~confer/2001/ccef/kaplan.pdf · Relevance **5/5**. Findings: (a) 1998 controls produced **faster, less painful recovery** than IMF-program peers; (b) controls successfully **shut the offshore ringgit market** and restored monetary autonomy; (c) "late" timing vs other crisis countries confounds naive comparisons. *Why it matters:* the doctrinal basis for Malaysia's non-internationalised ringgit — defines why our FX signal must lean on NDF/basis, not just onshore spot.

2. **The impact of foreign trades on emerging market liquidity** — Peranginangin, Y., Ali, A.Z., Brockman, P. & Zurbruegg, R. (2016), *Pacific-Basin Finance Journal* 40(A):1–16. Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X16300932 · RePEc: https://ideas.repec.org/a/eee/pacfin/v40y2016ipap1-16.html · PAYWALLED (ScienceDirect). Relevance **5/5**. Findings: one-way causality **gross foreign inflows → aggregate liquidity**; foreign trades *erode* Bursa liquidity; US uncertainty transmits to local liquidity via foreign-institution flows with **positive-feedback trading**. *Why it matters:* direct evidence that foreign order flow is destabilising/positive-feedback in Malaysia → supports a momentum-in-flows signal and a liquidity-stress overlay.

3. **Foreign equity flows: Boon or bane to the liquidity of the Malaysian stock market?** — Liew, P.X., Lim, K.P. & Goh, K.L. (2018), *North American Journal of Economics and Finance* 45:161–181. Link: https://www.sciencedirect.com/science/article/abs/pii/S1062940817302796 · RePEc: https://ideas.repec.org/a/eee/ecofin/v45y2018icp161-181.html · PAYWALLED. Relevance **5/5**. Findings: foreign institutions' **positive-feedback trading destabilises** the bourse; **local state-backed funds + proprietary day traders supply the liquidity** that absorbs foreign withdrawals since June 2013; US-market uncertainty is the external trigger. *Why it matters:* quantifies the **domestic-fund backstop** — the reason Malaysian foreign-flow→price impact is asymmetric/nonlinear and must be modelled state-dependently.

4. **Behavior of foreign investors in the Malaysian stock market in times of crisis: A nonlinear approach** — Goh, K.L. et al. (2019), *Journal of Asian Economics* 60:85–100. Link: https://www.sciencedirect.com/science/article/abs/pii/S1049007818300605 · RePEc: https://ideas.repec.org/a/eee/asieco/v60y2019icp85-100.html · OA copy: https://zuscholars.zu.ac.ae/works/655/ · Relevance **5/5**. Findings: STAR-STGARCH + GIRF on daily 1995–2015 data; foreigners **herded and reacted faster than locals during the 1997 Asian Crisis** but **behaved like locals in the GFC**; foreign capital raises volatility in *locally-rooted* crises. *Why it matters:* establishes **regime-dependence** of the flow→return link — flag crisis states explicitly in the model.

5. **When are Capital Controls Effective? Evidence from Malaysia and Thailand** — (2011), *International Economic Journal* 25(4):619–651. Link: https://ideas.repec.org/a/taf/intecj/v25y2011i4p619-651.html · PAYWALLED (Taylor & Francis). Relevance **4/5**. Findings: control effectiveness is state-contingent; Malaysia's 1998 outflow controls more effective than Thailand's 2006 inflow controls; effects on flows depend on macro conditions. *Why it matters:* calibrates how much policy/regime shifts distort the flow series in our sample.

6. **Malaysia's September 1998 Controls: Background, Context, Impacts, Comparisons, Implications, Lessons** — (UNCTAD/G-24 paper). Link: https://unctad.org/system/files/official-document/gdsmdpbg2420053_en.pdf · RePEc: https://ideas.repec.org/p/unc/g24pap/36.html · OA PDF (G-24): https://g24.org/wp-content/uploads/2023/10/Session-1_5-1.pdf · Relevance **4/5**. Findings: detailed anatomy of the controls package, the offshore-ringgit closure mechanism, and the rally in onshore equities as ringgit funds were trapped onshore. *Why it matters:* the institutional manual for understanding Malaysia's onshore/offshore split.

7. **Malaysian Capital Controls: Macroeconomics and Institutions** — (NBER chapter). OA PDF: https://www.nber.org/system/files/chapters/c0159/c0159.pdf · Relevance **3/5**. Findings: links control efficacy to institutional/political-economy context; cautions on attributing recovery solely to controls. *Why it matters:* governance/institutions as a Malaysia-specific flow modifier.

8. **Changes in Malaysia: Capital controls, prime ministers and political connections** — Johnson et al. (2010), *Pacific-Basin Finance Journal*. Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X10000399 · PAYWALLED. Relevance **4/5**. Findings: 1998 controls disproportionately benefited **politically connected firms**; cross-sectional stock-price evidence of connection value. *Why it matters:* political-connection premium is a Malaysia-specific cross-sectional driver foreigners price — relevant for stock selection / flow-target concentration.

9. **FTSE WGBI, US Balance-Sheet Policy and Foreign Holdings of Malaysian Government Securities** — (2020), *European Proceedings* (epsbs). Link: https://www.europeanproceedings.com/article/10.15405/epsbs.2020.10.8 · likely OA (European Proceedings). Relevance **4/5**. Findings: WGBI inclusion and US QE/balance-sheet policy jointly explain non-resident MGS holdings; index membership amplifies Fed-channel sensitivity. *Why it matters:* direct evidence that **bond-index + Fed** are the dominant foreign-bond-flow drivers — core Gravity X-variables for MYS.

10. **Foreign participation in the local-currency bond market (Malaysia chapter)** — BIS Papers No. 113 (2020), paper "h". OA PDF: https://www.bis.org/publ/bppdf/bispap113_h.pdf · Relevance **4/5**. Findings: foreign-holding share, investor composition (central banks vs benchmark trackers), and procyclicality of asset-manager flows; sensitivity of MGS yields to foreign positioning. *Why it matters:* primary-source decomposition of *which* foreign cohort drives bond flows (sticky vs hot money).

11. **Capital flows, exchange rates and financial stability (Malaysia)** — BIS Papers No. 171, paper "m" (BNM contribution). OA PDF: https://www.bis.org/publ/bppdf/bispap171_m.pdf · Relevance **4/5**. Findings: BNM's own framing of flow→FX→stability transmission; role of domestic institutional investors as shock absorbers; onshore-FX-market development post-NDF-ban. *Why it matters:* the central bank's own model of the transmission Gravity is trying to trade.

12. **Foreign ownership and stock market liquidity** — (2017), *International Review of Economics & Finance* / related. Link: https://www.sciencedirect.com/science/article/abs/pii/S1059056017301600 · PAYWALLED. Relevance **3/5**. Findings: foreign-ownership level vs liquidity relationship in EM (Malaysia-inclusive sample); thresholds in the ownership-liquidity link. *Why it matters:* supports a nonlinear foreign-ownership→liquidity term.

13. **More shareholders, higher liquidity? Evidence from an emerging stock market** — (2020), *Emerging Markets Review* 44. Link: https://ideas.repec.org/a/eee/ememar/v44y2020ics1566014118305016.html · PAYWALLED. Relevance **3/5**. Findings: Bursa Malaysia ownership-breadth and liquidity dynamics. *Why it matters:* microstructure context for how foreign entry/exit changes tradeability.

14. **Foreign investors and stock price efficiency: thresholds, underlying channels and investor heterogeneity** — (2015), *Journal of Banking & Finance* (EM/Malaysia-relevant sample). Link: https://www.sciencedirect.com/science/article/abs/pii/S1062940815001230 · PAYWALLED. Relevance **3/5**. Findings: threshold effects of foreign ownership on price efficiency; heterogeneity across foreign-investor types. *Why it matters:* informs whether foreign flow improves or distorts price discovery (signal-quality input).

15. **Pull and push factors as determinants of foreign portfolio investment in the emerging market (Malaysia focus)** — (preprint/RG). Link: https://www.researchgate.net/publication/347648745 · OA (ResearchGate). Relevance **3/5** (down-weighted: overlaps global push-pull canon, kept only for Malaysia-specific coefficients — GDP growth, openness, US inflation as MYS pull/push). *Why it matters:* gives Malaysia-specific magnitudes for standard macro drivers; treat as supplementary, not core.

---

## 5. ScienceDirect / paywalled queue

Papers below need institutional access or author-PDF retrieval (no confident direct-OA link found):

- Peranginangin et al. (2016), *Pacific-Basin Finance Journal* 40(A):1–16 — `S0927538X16300932` — **ScienceDirect, paywalled**. (CFA Digest summary exists: https://rpc.cfainstitute.org/research/cfa-digest/2017/01/the-impact-of-foreign-trades-on-emerging-market-liquidity-digest-summary)
- Liew, Lim & Goh (2018), *N. Am. J. Econ. Finance* 45:161–181 — `S1062940817302796` — **ScienceDirect, paywalled**. (Author copies may exist on Lim Kian-Ping / UM repository.)
- Goh et al. (2019), *J. Asian Economics* 60:85–100 — `S1049007818300605` — **ScienceDirect, paywalled** (OA mirror at zuscholars.zu.ac.ae/works/655 — verify).
- Johnson et al. (2010), *Pacific-Basin Finance Journal* — `S0927538X10000399` — **ScienceDirect, paywalled**. (NBER WP version likely OA — search NBER w8521-era.)
- "When are Capital Controls Effective?" (2011), *Int. Economic Journal* 25(4) — **Taylor & Francis, paywalled**.
- Foreign ownership & liquidity (2017), `S1059056017301600` — **ScienceDirect, paywalled**.
- "More shareholders, higher liquidity?" (2020), *Emerging Markets Review* 44 — **ScienceDirect, paywalled**.
- Foreign investors & price efficiency (2015), `S1062940815001230` — **ScienceDirect, paywalled**.

**Likely-OA, fetch directly (see .urls.txt):** Kaplan-Rodrik NBER PDFs; UNCTAD & G-24 1998-controls papers; NBER c0159 chapter; BIS Papers 113h, 171m; European Proceedings epsbs.2020.10.8.
