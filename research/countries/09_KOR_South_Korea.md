# South Korea (KOR) — Gravity Country Dossier

> Scope: South Korea only. Global/methodology canon (push-pull surveys, Diebold-Yilmaz,
> carry, ETF/order-flow theory) lives in the global clusters and is deliberately NOT repeated here.
> This file is meant to stand alone for understanding KOR capital-flow microstructure.

South Korea is the cleanest "developed-market microstructure on emerging-market plumbing"
case in our universe. It has the single most-studied foreign-equity-flow dataset in the
world (the KRX investor-type tape that produced Choe-Kho-Stulz), a deep and fully-open
KTB bond market that **just entered FTSE WGBI (effective April 2026)**, and — uniquely — a
recently (2023-24) liberalised FX/registration regime that materially changes how a foreign
flow translates into KRW. For a flow-detection algo, KOR is a place where the flow is
*directly observable daily* (rare) and where the FX consequence is increasingly muddied by
huge *resident outflows* (NPS + retail "seohaki" buying of US equities), so the naive
"net-buy in → KRW up" mapping has broken down post-2024.

---

## 1. Market structure (foreigner view)

### FX — KRW, convertibility & regime
- **Managed float, partially convertible, historically NDF-dominated — but mid-liberalising.**
  KRW has long been *non-internationalised*: non-residents were restricted from borrowing
  KRW onshore, so offshore hedging migrated to the **USD/KRW NDF**. KRW/USD is **by far the
  largest NDF pair globally** (BIS); NDF turnover grew >50% 2013–2016.
- **Onshore–offshore are tightly integrated** (unusual for an NDF currency): Korea *allowed*
  domestic banks to participate in the NDF market, so Korean banks arbitrage onshore-forward
  vs NDF and the onshore/offshore implied-yield gap sits near zero even in stress (contrast
  with India/PHP/IDR where the wedge blows out). For our algo this means the NDF basis is a
  *weak* stress signal for KOR — look at the spot/forward and the CDS instead.
- **2023-24 reform = regime change.** Two structural shifts a foreigner must price in:
  1. **FX market opening to Registered Foreign Institutions (RFIs).** From mid-2024 qualified
     offshore banks can deal *directly* in the onshore interbank KRW market (≈40 RFIs registered).
  2. **Extended onshore trading hours to 02:00 KST** (aligned to London close), from July 2024.
  Combined intent: move KRW toward deliverable/24-hour status and shrink the NDF's role.
     This is the prerequisite FTSE cited for WGBI inclusion.
- **BOK intervenes** (smoothing, both directions); reserves ≈ $410bn range. KRW is a classic
  **high-beta global-risk / VIX / semiconductor-cycle proxy** currency.

### Equity — KOSPI/KOSDAQ
- **Korea Exchange (KRX)**; main board **KOSPI** (847 listed co. end-2025), tech board **KOSDAQ**.
- **Index: KOSPI Composite**; KOSPI market cap ≈ **KRW 3,478tn (~US$2.4tn) end-2025** (Korea
  ranked ~6th-largest equity market globally by mid-2026 after a ~59% 2025 KOSPI rally).
- **Foreign ownership limits: essentially none for the broad market** since the 1998 full
  opening — except sectoral caps on a handful of strategic names (e.g. KEPCO, telecoms/KT,
  airlines, broadcasting). Foreigners hold a large share of blue-chips (Samsung Electronics
  free-float is heavily foreign-owned).
- **Foreign-investor registration (IRC) ABOLISHED 14 Dec 2023** — the ~30-yr-old Investment
  Registration Certificate gone; foreigners now trade with an **LEI (entities) or passport
  (individuals)**. New foreign account openings jumped to 300–400/month vs ~105/yr IRC issuance.
- **MSCI status: still EMERGING MARKET** (MSCI has not upgraded KOR to DM; the missing
  pieces have been FX accessibility + short-selling rules — a live re-classification debate).
  FTSE Russell already classifies KOR equities as **Developed**.

### Government bonds — KTB
- **KTB market fully open to foreigners since 1998**; deep, liquid, diverse maturities; KRW
  non-reserve currency → flows are volatile.
- **Index membership — the big 2024-26 catalyst:**
  - **FTSE WGBI: inclusion announced 8 Oct 2024; phased in from ~April 2026**, est. weight
    **~2.08% (≈9th largest in WGBI)**. Triggered estimated passive + active inflows of
    tens of $bn (sell-side estimates KRW 60–80tn / ~$40–55bn over the following months;
    early data showed ~KRW 8tn net foreign bond buying in the first two weeks, Japanese
    funds prominent).
  - **JPM GBI-EM: KOR is NOT a standard constituent** (excluded historically on the
    onshore-access/registration frictions — a reason the WGBI/DM-style inclusion matters more).
  - Foreign holding share of KTBs ≈ **24.6% → 25.0%** in the weeks around WGBI inclusion.
- For our algo: **WGBI inclusion is a one-off, partly-predictable passive demand shock** on
  KTB and a structural KRW support — but see §3 on why it has been swamped by outflows.

---

## 2. Foreign-flow data sources

The KOR advantage: **foreign net-buy is published daily and disaggregated by investor type.**

- **KRX Information Data System (data.krx.co.kr, English).** Daily trading by investor type
  (Foreign / Institution / Individual / others), net buy/sell in KRW, for KOSPI, KOSDAQ and
  individual stocks. This is the *exact tape* Choe-Kho-Stulz used. PRIMARY EQUITY-FLOW SOURCE.
  - URL: https://data.krx.co.kr/contents/MDC/MAIN/main/index.cmd?locale=en
  - Global mirror: https://global.krx.co.kr/
- **Financial Supervisory Service (FSS)** — monthly **"Foreign Investors' Stock and Bond
  Investment Trends"** press release: net listed-stock and net listed-bond buying by
  foreigners, plus holdings/share by region. (e.g. May 2026: foreigners net-sold KRW 47.0tn
  stocks, net-bought KRW 8.8tn bonds.) URL: https://www.fss.or.kr/eng/main/main.do
- **Bank of Korea (ECOS / BOK statistics)** — Balance of Payments financial account, portfolio
  investment (assets vs liabilities), FX reserves, and resident *outward* portfolio investment
  (critical for the NPS/retail-outflow story in §3). https://ecos.bok.or.kr / https://www.bok.or.kr/eng
- **Ministry of Economy & Finance (MOEF, english.moef.go.kr)** — KTB / WGBI press releases,
  FX-reform notices (RFI, extended hours). Debt-office issuance data.
- **US-listed single-country ETF (offshore demand proxy):**
  - **EWY — iShares MSCI South Korea ETF** (NYSE Arca; ISIN US4642867729; tracks MSCI Korea
    25/50; ER 0.59%). The most liquid US-listed pure-KOR vehicle — use creation/redemption &
    flow as a real-time *offshore* sentiment proxy (complements the onshore KRX tape).
  - Others: FLKR (Franklin FTSE South Korea), HEWY (hedged).
- Index-flow watch: **FTSE Russell WGBI / MSCI** rebalance notices (research.ftserussell.com)
  drive predictable passive KTB/equity demand.

---

## 3. Country-specific drivers

What actually moves KOR foreign flows / KRW / KTB yields / KOSPI:

1. **The global semiconductor / memory (DRAM/HBM) cycle.** Samsung Electronics + SK Hynix
   dominate KOSPI cap and export earnings; AI/HBM demand drove the 2025 ~80%-of-foreign-buying-
   in-semis and the KOSPI melt-up. Foreign equity flow into KOR ≈ a leveraged bet on the
   global chip cycle. This is the single most KOR-specific equity-flow driver.
2. **Global risk / VIX / DXY.** KRW and KTB flows are highly VIX-sensitive (BOK 2018: in stress,
   VIX dominates; in calm, fundamentals dominate). KRW is a high-beta risk currency.
3. **US–KOR rate differential & UST term structure** (KTB–UST yields are internationally
   linked). Widening US 3y advantage pulls money out and pressures KRW.
4. **THE post-2024 anomaly — resident outflows now dominate the BoP.** Korea ran a *record
   ~$120bn current-account surplus in 2025* yet KRW stayed weak, because:
   - **National Pension Service (NPS)** keeps raising its foreign allocation (~$40bn equity
     outflow; began strategic FX hedging, ~$54bn of dollar forwards sold).
   - **Retail "seohaki"** Koreans buying US equities (Tesla/Nvidia/S&P) = persistent USD demand.
   This breaks the textbook surplus→strong-currency link. **Critical for our algo:** a positive
   foreign *inflow* signal into KOR can be fully offset by larger resident *outflow* — must net
   foreign liabilities against resident assets, not read foreign net-buy in isolation.
5. **Index-inclusion mechanics:** FTSE WGBI phase-in (KTB), MSCI EM→DM re-classification debate
   (equity) — discrete, partly-forecastable passive flows.
6. **Regulatory regime shifts** (IRC abolition, FX hours/RFI) lower friction and change the
   *speed* with which a flow hits KRW — a structural break to date-window any backtest around.
7. **Short-selling bans /政策 interventions** episodically distort foreign positioning.

---

## 4. Key papers

> Note: Korea has an unusually deep *empirical* literature because the KRX investor-type tape
> is uniquely granular. The Choe-Kho-Stulz trilogy is the global reference point for
> foreign-investor behaviour in any emerging market.

1. **Do Foreign Investors Destabilize Stock Markets? The Korean Experience in 1997**
   — Choe, Kho, Stulz — 1999 — *Journal of Financial Economics* 54(2):227–264.
   Link: https://www.sciencedirect.com/science/article/abs/pii/S0304405X99000379 ·
   NBER WP (OA): https://www.nber.org/papers/w6661 · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=103288
   OA-PDF: https://www.nber.org/system/files/working_papers/w6661/w6661.pdf
   Relevance **5/5**. (a) Strong positive-feedback trading + herding by foreigners *before* the
   1997 crisis; (b) but NO evidence foreign selling destabilised prices — market adjusted fast;
   (c) price impact of foreign trades largely temporary.
   *Why it matters:* the foundational result that foreign net-buy = positive-feedback/momentum,
   not contrarian — our flow signal should expect trend-following, mean-reverting price impact.

2. **Do Domestic Investors Have an Edge? The Trading Experience of Foreign Investors in Korea**
   — Choe, Kho, Stulz — 2005 — *Review of Financial Studies* 18(3):795–829.
   Link: https://academic.oup.com/rfs/article/18/3/795/1599288 · NBER WP: https://www.nber.org/papers/w8073
   OA-PDF: https://www.nber.org/system/files/working_papers/w8073/w8073.pdf
   Relevance **5/5**. (a) Foreigners pay MORE than domestics for the same stock (information
   disadvantage / worse execution); (b) effect concentrated in medium/large trades; (c)
   foreigners prefer large, well-disclosed firms.
   *Why it matters:* foreign flow carries an execution/timing cost — the *price* a flow pays is
   informative; helps calibrate expected slippage and the home-bias direction of any signal.

3. **Determinants of Capital Flows in the Korean Bond Market**
   — Soohyon Kim — 2018 — Bank of Korea WP 2018-44.
   Link: https://ideas.repec.org/p/bok/wpaper/1844.html
   OA-PDF: http://papers.bok.or.kr/RePEc_attach/wpaper/english/wp-2018-44.pdf
   Relevance **5/5**. (a) Interest-rate differentials have only *minor* impact on aggregate KTB
   flows; (b) dominant driver = FX reserves held by *major central banks* (global liquidity);
   (c) global & local risk indicators explain sectoral variation.
   *Why it matters:* tells us NOT to over-weight the carry/rate-diff signal for KOR bonds —
   global-liquidity proxies dominate. Directly shapes feature selection for KTB flow.

4. **Recent Shifts in Capital Flow Patterns in Korea: An Investor Base Perspective**
   — IMF (Y. Park et al.) — 2019 — IMF WP 19/262.
   Link: https://www.elibrary.imf.org/view/journals/001/2019/262/article-A001-en.xml
   OA-PDF: https://www.imf.org/-/media/Files/Publications/WP/2019/English/wpiea2019262-print-pdf.ashx
   Relevance **4/5**. (a) Composition of KOR flows shifted (banking→portfolio/official); (b)
   investor-base heterogeneity changes flow volatility & VIX-sensitivity; (c) official/reserve
   buyers stabilise, leveraged investors destabilise.
   *Why it matters:* segmenting the flow by investor type changes its predictive sign/persistence.

5. **Trading Behavior, Performance, and Stock Preference of Foreigners, Local Institutions,
   and Individual Investors: Evidence from the Korean Stock Market**
   — Bae, Yamada, Ito (Bae et al.) — 2011 — *Asia-Pacific Journal of Financial Studies* 40(2).
   Link: https://onlinelibrary.wiley.com/doi/10.1111/j.2041-6156.2011.01037.x
   Relevance **4/5**. (a) Foreigners earn the best risk-adjusted performance; (b) foreigners are
   momentum/large-cap; (c) individuals are contrarian and lose. PAYWALLED (Wiley).
   *Why it matters:* confirms the three-way investor-type split in the KRX tape has distinct,
   exploitable behavioural signatures — foreigners = informed/momentum leg.

6. **Do Foreign Investors Destabilize Stock Markets? A Reexamination of Korea in 2008**
   — H. Yang — 2017 — *Asia-Pacific Journal of Financial Studies* 46(3).
   Link: https://onlinelibrary.wiley.com/doi/10.1111/ajfs.12189
   Relevance **4/5**. (a) Re-tests CKS during the GFC; (b) again finds feedback trading but
   limited lasting destabilisation; (c) foreign selling impact temporary. PAYWALLED (Wiley).
   *Why it matters:* out-of-sample (2008) confirmation that foreign flow → transient price
   impact, supporting a mean-reversion overlay on the flow signal.

7. **The Impact of Foreign Investors on the Stock Price of Korean Enterprises during the
   Global Financial Crisis** — Kim & co-authors — 2019 — *Sustainability* 11(6):1576.
   Link: https://www.mdpi.com/2071-1050/11/6/1576
   OA-PDF: https://www.mdpi.com/2071-1050/11/6/1576/pdf
   Relevance **3/5**. (a) Foreign positive-feedback trading concentrated in Samsung; (b) raised
   volatility in the two largest conglomerates (~25% of KOSPI cap); (c) firm-level heterogeneity.
   *Why it matters:* foreign flow is concentration-driven (chaebol/semis) — index-level flow is
   really a few-name bet; supports a Samsung/SK-Hynix-weighted flow feature. (OPEN ACCESS — MDPI.)

8. **Determinants of Capital Flows to Emerging Markets / Korea-specific BoK & ADB work on
   managing capital flows** — Soyoung Kim — ADBI Discussion Paper 88 ("Managing Capital Flows:
   The Case of the Republic of Korea").
   OA-PDF: https://www.adb.org/sites/default/files/publication/156727/adbi-dp88.pdf
   Relevance **3/5**. (a) KOR macroprudential/capital-flow-management toolkit; (b) flow surges
   vs reversals and policy response; (c) sterilisation limits.
   *Why it matters:* documents the policy reaction function that can clip extreme flow signals.

9. **Capital Flows and Effects on Financial Markets in Korea** — Bank of Korea — BIS Papers 44.
   OA-PDF: https://www.bis.org/publ/bppdf/bispap44p.pdf
   Relevance **3/5**. (a) Central-bank-eye view of how portfolio flows transmit to KRW, equities,
   KTB yields; (b) bond-vs-equity flow asymmetry; (c) carry-trade/yen-funding episodes.
   *Why it matters:* BOK's own transmission map — useful priors for which asset a flow hits first.

10. **International linkages of term structures: US and Korea Treasury bond yields**
    — 2023 — *Journal of International Money & Finance* (ScienceDirect S0261560623001250).
    Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560623001250
    Relevance **4/5**. (a) KTB term structure is tightly co-moving with UST; (b) spillover is
    asymmetric / stronger at the long end; (c) US factor dominates KTB yield variation.
    *Why it matters:* a KTB-yield flow model must control for UST — the foreign bond-flow signal
    is partly a US-rate echo. PAYWALLED (ScienceDirect).

11. **What Makes the Korean Won Move? Key Drivers to Watch** — AMRO (regional surveillance note).
    Link: https://amro-asia.org/what-makes-the-korean-won-move-key-drivers-to-watch/
    Relevance **3/5** (practitioner). (a) KRW driven by semiconductor export cycle, DXY, US-KOR
    rate gap; (b) growing role of resident outflows (NPS/retail); (c) current-account–FX decoupling.
    *Why it matters:* concise, current driver checklist that matches §3 — good feature shortlist.

12. **Foreign exchange market developments and intervention in Korea** — Bank of Korea — BIS Papers 73o.
    OA-PDF: https://www.bis.org/publ/bppdf/bispap73o.pdf
    Relevance **3/5**. (a) NDF/onshore integration mechanics; (b) BOK smoothing operations; (c)
    how flow→KRW is mediated by bank balance sheets.
    *Why it matters:* explains why the KOR NDF basis is a weak stress signal (banks arbitrage it).

13. **Recent Shifts / Investor-Base & the WGBI inclusion impact** — MOEF press release: "Korea's
    Inclusion in the FTSE Russell World Government Bond Index" + BNY iFlow WGBI note (24 Oct 2024).
    Link: https://english.moef.go.kr/pc/selectTbPressCenterDtl.do?boardCd=N0001&seq=5979 ·
    BNY: https://www.bny.com/assets/corporate/documents/content/iflow-archive/morning-briefing/mb-2024-10-24.pdf
    Relevance **4/5** (event study). (a) ~2.08% WGBI weight; (b) ~$40–55bn projected passive+active
    KTB inflow; (c) foreign KTB share 24.6→25.0%.
    *Why it matters:* a datable, partly-predictable passive-demand shock to model as a flow event.

---

## 5. ScienceDirect / paywalled queue

Fetch via institutional access / publisher when available:

- **Choe, Kho, Stulz (1999)** — JFE 54(2) — https://www.sciencedirect.com/science/article/abs/pii/S0304405X99000379
  (OA substitute exists: NBER w6661 PDF — already captured.)
- **Choe, Kho, Stulz (2005)** — RFS 18(3) — https://academic.oup.com/rfs/article/18/3/795/1599288
  (OA substitute: NBER w8073 PDF — captured.)
- **Bae et al. (2011)** — APJFS 40(2) — Wiley — https://onlinelibrary.wiley.com/doi/10.1111/j.2041-6156.2011.01037.x
- **Yang (2017)** — APJFS 46(3) — Wiley — https://onlinelibrary.wiley.com/doi/10.1111/ajfs.12189
- **International linkages of term structures: US and Korea Treasury bond yields (2023)** — JIMF —
  https://www.sciencedirect.com/science/article/abs/pii/S0261560623001250
- **Do domestic or foreign institutional investors matter? Firm information asymmetry in Korea** —
  Pacific-Basin Finance Journal — https://www.sciencedirect.com/science/article/abs/pii/S0927538X22000221
- **IMF Article IV 2025 — Republic of Korea** (FX/CA-decoupling, NPS hedging detail) —
  https://www.imf.org/-/media/files/publications/cr/2025/english/1korea2025003-source-pdf.pdf (OA, large)

---

### Confirmed OA-PDF set (see .urls.txt)
NBER w6661, NBER w8073, BOK WP 2018-44, IMF WP 19/262, MDPI Sustainability 11/1576,
ADBI DP-88, BIS Papers 44p, BIS Papers 73o, BNY WGBI iFlow note.
