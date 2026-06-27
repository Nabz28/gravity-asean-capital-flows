# Philippines (PHL) — Gravity Country Dossier

> Scope: Philippines-only capital-flow microstructure + best country-specific empirical studies, for a cross-border flow-detection / flow-trading algo (instruments = FX, equity, bonds). Global/methodology canon (push-pull surveys, Diebold-Yilmaz, carry, ETF/order-flow theory) lives in the global clusters and is deliberately NOT repeated here.

---

## 1. Market structure (foreigner view)

**FX — regime & convertibility.**
- The peso (PHP) is a **freely floating, market-determined rate**. The Bangko Sentral ng Pilipinas (BSP) runs an inflation-targeting regime and intervenes only to smooth excessive volatility — it does **not** pre-announce interventions and states intervention targets inflation, not a level/flows (BSP, 2025).
- **Current account is fully convertible.** Capital-account transactions are convertible but subject to **BSP registration** if the investor wants guaranteed access to the formal FX market for repatriation (see §2). FX rules sit in the *Manual of Regulations on Foreign Exchange Transactions* (FX Manual); BSP has progressively liberalised since the 1990s.
- **Onshore vs offshore / NDF.** The PHP is **partially offshore-traded via a deliverable onshore forward market AND an offshore non-deliverable forward (NDF) market**. Onshore NDFs are regulated: banks need a Type-2 derivatives licence; a domestic bank's gross peso-NDF exposure is capped at **20% of unimpaired capital**. NDF contracts with *residents* must net-settle in PHP; with *non-residents* settlement may be in USD. **Peso NDF volumes are small** relative to spot, reflecting limited foreign asset participation — practically important: the offshore NDF is the cleanest tradable hedge/expression for a foreign flow view, but it is thin.
- BSP also runs the **Currency Rate Risk Protection Program (CRRP)** — a domestic-only PHP-settled NDF hedging facility used to absorb importer USD demand and relieve depreciation pressure (a policy signal worth watching).

**Equity — limits, index, size.**
- Single venue: **The Philippine Stock Exchange (PSE)**. Benchmark = **PSEi (30 constituents)**, plus the All Shares and sector indices.
- **Constitutional 60-40 rule:** general foreign-ownership limit is **40%** of a listed company; specific sectors (mass media, public utilities under the older definition, land) are tighter. Enforced jointly by the SEC and PSE — once the foreign-ownership limit (FOL) is hit, no further foreign registration is allowed and excess foreign shares cannot be booked. Practically, **foreign-board / "foreign-room" constraints exist on the most-owned blue chips**, which can distort the marginal price foreigners pay and matters for flow-to-price mapping.
- Approx market cap: PSE total market capitalisation is on the order of **~US$240-280bn** (PHP ~14-16tn); free float and foreign-investable cap are a fraction of that. The market is small, concentrated, and notorious as a chronic under-performer (the PSEi is one of the world's weaker EM benchmarks over the 2020s) — relevant because foreign flows have outsized marginal price impact in a thin tape.

**Government bonds — foreign access, index membership, foreign share.**
- Peso government securities (GS) are issued by the **Bureau of the Treasury (BTr)**. Foreign investors access them via custodian/settlement (Clearstream/Euroclear linkages; local custodian + BSP registration). Withholding-tax and secondary-liquidity reforms (repo market, IRS market, streamlined tax for foreigners) have been pushed to widen access.
- **Index membership (the key 2026 catalyst):** Philippine peso GS will **enter the J.P. Morgan GBI-EM (Global Diversified) index beginning 29 January 2027**, with a projected weight of **~1.78%** (~9 eligible bonds, ~US$49bn). This is a scheduled, mechanical foreign-inflow event — exactly the kind of pre-dateable flow our algo should exploit. Philippines is **not** in FTSE WGBI (developed-market local-currency index).
- **Foreign holding share is low but rising:** foreign ownership of peso GS rose from **~1.83% (2021) → 4.2% (end-2024) → ~6.03% (Aug 2025, ≈US$12.8bn)**. Low base = high sensitivity of yields/PHP to incremental foreign positioning, and large headroom for the GBI-EM-driven inflow.

---

## 2. Foreign-flow data sources

**Equity (best high-frequency flow signal):**
- **PSE "Daily Foreign Buying and Selling"** — official daily foreign net-buy/sell value series.
  - URL: https://www.pse.com.ph/historical_data/daily-foreign-buying-and-selling/
- **PSE Daily Quotation Report (DQR)** — end-of-day per-security price/volume/value **plus net foreign transactions**; also sector summaries. Via https://www.pse.com.ph/market-report/ and PSE EDGE (https://edge.pse.com.ph/).
- **PSE Monthly Report** — foreign participation rate, value turnover, index performance (ISSN 0118-1769). Sample: https://documents.pse.com.ph/

**Balance-of-payments / registered portfolio flows (the "hot money" series):**
- **BSP Registered Foreign Portfolio Investment** — monthly gross inflows/outflows and net, split by instrument incl. **"PSE-Listed Securities"** and peso GS. Compiled by BSP's International Operations Dept + custodian-bank reports. This is the canonical *registered* foreign portfolio-flow series ("hot money").
  - BSP External Accounts statistics: https://www.bsp.gov.ph/SitePages/Statistics/External.aspx (TabId=7)
  - Mirror w/ history (Jan-1998 onward) via CEIC: https://www.ceicdata.com/en/philippines/foreign-portfolio-investment-inflows-and-outflows
  - Context: inflows averaged ~US$820m/mo (1998-2018), peak US$3.5bn (Apr-2013); BSP publishes a monthly "foreign portfolio investment" press release.

**Government-bond foreign holdings:**
- **Bureau of the Treasury (BTr)** — foreign-ownership share of peso GS (the 6.03%-as-of-Aug-2025 series). https://www.treasury.gov.ph/
- BSP balance-of-payments debt-security flows complement this.

**US-listed single-country ETF (offshore foreign-demand proxy):**
- **iShares MSCI Philippines ETF — ticker `EPHE`** (NYSE Arca; tracks MSCI Philippines IMI 25/50; AUM ≈ US$120-130m). Daily creations/redemptions + premium/discount to NAV are a clean, US-hours proxy for offshore foreign appetite when the PSE tape is closed. Fund page: https://www.ishares.com/us/products/239675/ishares-msci-philippines-etf

---

## 3. Country-specific drivers

What empirically moves PHL foreign flows / PHP / yields / equities (Philippines-specific, beyond generic global risk-on/off):

1. **Foreign equity flows are trend-chasing (positive-feedback) and autocorrelated** — French & Vishwakarma (2013) show unexpected foreign-flow shocks raise PSE *and* USD/PHP conditional volatility for 2-3 weeks afterward. So flows are momentum-driven AND volatility-inducing: a self-reinforcing signal our algo can ride, but with a short half-life.
2. **Composition matters for the peso:** portfolio + "other" (bank-loan) inflows appreciate the real exchange rate **faster than FDI** (Jongwanich & Kohpaiboon, 2013). Hot/portfolio money is the FX-moving component — exactly what daily PSE foreign-net-buy + registered FPI capture.
3. **Index-inclusion mechanics (2026-27):** scheduled **GBI-EM entry (Jan-2027)** is a dateable, benchmark-driven inflow into peso GS → yield compression + PHP support. Pre-positioning ahead of the rebalance is a textbook flow trade.
4. **Push dominance with local amplifiers:** for EM Asia incl. PHL, **US rates / global risk (push)** dominate portfolio flows, but **domestic money-supply growth and country-risk/rating** amplify (Bayangos & Moreno, 2021; IMF/NBER EM-Asia evidence). PHL credit-rating upgrades and BSP policy gaps vs the Fed are local catalysts.
5. **Peso is a consistent shock-RECEIVER** in cross-border-flow spillover networks (Bathia et al., 2023) — equity-market shocks propagate INTO the PHP via portfolio rebalancing. Implication: PSE foreign-flow shocks lead PHP moves (directional ordering for the algo: equity flow → FX).
6. **Strong negative PSEi↔USD/PHP relationship** (correlation ≈ -0.56; VECM shows unidirectional causality from peso-dollar to PSEi volatility) — a weaker peso historically coincides with weaker equities for foreigners (USD-return doom-loop), reinforcing the flow-out / depreciation feedback.
7. **Remittances & current-account structure** provide a persistent FX cushion that dampens depreciation (large OFW remittance inflows) — a PHL-specific stabiliser that mutes flow-driven FX moves relative to peers.
8. **BSP smoothing intervention + CRRP** caps realised PHP volatility (intervention effective at reducing peso-dollar CV/SD post-GFC; Bayangos WPS 2018-02) — meaning flow signals show up more in *spot direction over days/weeks* than in intraday vol spikes.
9. **Thin float / foreign-room limits** on blue chips → outsized marginal price impact of foreign net-buying in a small, concentrated PSEi; flow-to-return elasticity is high.

---

## 4. Key papers

1. **Volatility and foreign equity flows: evidence from the Philippines** — Joseph J. French, Vijay K. Vishwakarma — 2013 — *Studies in Economics and Finance* 30(1): 4-21. Link: https://doi.org/10.1108/10867371311300919 · OA-PDF: PAYWALLED (Emerald). Relevance **5/5**. Findings: (a) SVARX-GARCH on **daily** PHL foreign-equity-flow data; (b) unexpected foreign-flow shocks raise PSE conditional volatility ~2 weeks and USD/PHP variance ~2-3 weeks; (c) foreigners are **trend-chasers**, flows autocorrelated. Why it matters: the single most flow-microstructure-relevant PHL paper — directly tells us flow→vol horizon and that foreign flow leads FX.

2. **Capital flows and real exchange rates in emerging Asian countries** — Juthathip Jongwanich, Archanun Kohpaiboon — 2013 — *Journal of Asian Economics* 24: 138-146. Link: https://www.sciencedirect.com/science/article/abs/pii/S1049007812000942 · SSRN preprint OA: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1677765 · OA-PDF: SSRN (likely). Relevance **4/5**. Findings: dynamic panel 2000-09; portfolio + other-investment flows appreciate the RER **faster than FDI**; inflows/outflows asymmetric. Why it matters: tells the algo *which* flow component (portfolio/hot) drives PHP — the component our daily series captures.

3. **Cross-border capital flows and information spillovers across the equity and currency markets in emerging economies** — Deven Bathia, Riza Demirer, Román Ferrer, Muhammad Raheem — 2023 — *Journal of International Money and Finance* 139, 102842. Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560623001493 · RePEc: https://ideas.repec.org/a/eee/jimfin/v139y2023ics0261560623001493.html · OA-PDF: PAYWALLED (ScienceDirect). Relevance **4/5**. Findings: debt/equity-flow causality on equity↔FX spillovers concentrated in lower quantiles; flows propagate **equity→currency** (portfolio-rebalancing); **PHP is a consistent shock receiver**. Why it matters: validates ordering equity-flow → PHP and identifies tail-quantile regimes for the algo.

4. **What Drives Cross-Border Bank Flows?** (BSP Discussion Paper Series No. 2021-04) — Veronica B. Bayangos, Ramon Moreno — 2021 — *BSP Discussion Papers*. Link: https://www.bsp.gov.ph/Pages/MediaAndResearch/PublicationsAndReports/Discussion%20Papers/DP202104.pdf · CEMLA version: https://www.cemla.org/actividades/2022-final/2022-07-cemla-frbny-ecb-conference/papers/Bayangos_Moreno%20-%20What%20Drives%20Cross-Border%20updated-v1.pdf · OA-PDF: YES (BSP). Relevance **4/5**. Findings: universe of internationally-active banks in PHL; push (global risk/US rates) vs pull (domestic output, asset returns, country risk) decomposition of cross-border bank flows into the Philippines. Why it matters: the authoritative central-bank read on PHL flow drivers — calibrates which macro inputs feed the flow model.

5. **Foreign Exchange Interventions, Capital Outflows, and Financial Vulnerabilities** (BSP Working Paper Series No. 2018-02) — Veronica B. Bayangos et al. — 2018 — *BSP WPS*. Link: https://www.bsp.gov.ph/Media_And_Research/WPS/WPS201802.pdf · OA-PDF: YES (BSP). Relevance **4/5**. Findings: BSP intervention significantly reduced peso-dollar CV/SD post-GFC; intervention interacts with capital outflows and bank balance-sheet vulnerabilities. Why it matters: tells the algo that BSP smoothing dampens FX vol — flow signals manifest in *direction over days*, not intraday spikes; intervention is a confounder to model.

6. **Capital Flow Measures and Domestic Macroprudential Policy in Asian Emerging Economies: Have These Been Effective?** (BSP WPS No. 2017-01) — Veronica B. Bayangos — 2017 — *BSP WPS*. Link: https://www.bsp.gov.ph/Media_And_Research/WPS/WPS201701.pdf · OA-PDF: YES (BSP). Relevance **3/5**. Findings: evaluates effectiveness of capital-flow management + macroprudential tools across Asian EMs incl. PHL on the volatility/size of flows. Why it matters: flags regime/policy breaks (CFM activations) that can distort the flow-to-price relationship.

7. **Managing Capital Flows: The Case of the Philippines** (ADBI Discussion Paper No. 91) — Josef T. Yap — 2008 — *Asian Development Bank Institute*. Link: https://www.adb.org/sites/default/files/publication/156730/adbi-dp91.pdf · OA-PDF: YES (ADB). Relevance **3/5**. Findings: characterises PHL surge episodes, remittance-driven inflows, sterilisation costs, and the policy trilemma during the mid-2000s surge. Why it matters: historical anatomy of PHL flow surges/stops — base rates and episode taxonomy for backtesting.

8. **Capital Flows and Financial Assets in the Philippines: Determinants, Consequences and Challenges for the Central Bank** (BIS Papers No. 44) — BSP / Bangko Sentral ng Pilipinas — 2008 — *BIS Papers* contribution. Link: https://www.bis.org/publ/bppdf/bispap44t.pdf · OA-PDF: YES (BIS). Relevance **3/5**. Findings: central-bank account of how portfolio flows transmit to PHL asset prices, FX, and liquidity; sterilisation and reserve-management responses. Why it matters: maps the flow→asset-price transmission chain from the policymaker's side.

9. **Analysing the macroeconomic drivers of stock market development in the Philippines** — (Cogent Economics & Finance) — 2018 — *Cogent Economics & Finance* 6(1): 1451265. Link: https://www.tandfonline.com/doi/full/10.1080/23322039.2018.1451265 · OA-PDF: YES (open-access, Taylor & Francis Cogent). Relevance **3/5**. Findings: ARDL bounds; long-run drivers of PSE development incl. exchange rate, money supply, and openness. Why it matters: identifies the slow-moving macro covariates that frame the equity-flow environment.

10. **A multi-dimensional financial development index for the Philippines** — — 2024 — *(Elsevier journal, ScienceDirect)*. Link: https://www.sciencedirect.com/science/article/pii/S266614382400036X · OA-PDF: check (some ScienceDirect OA). Relevance **2/5**. Findings: builds a composite financial-development/market-depth index for PHL across depth/access/efficiency. Why it matters: market-depth proxy that conditions how strongly a given foreign flow moves prices (depth as a state variable).

11. **Stock Market Integration: Case of the Philippines** — (UP/Philippine Management Review) — *Philippine Management Review*. Link: https://pmr.upd.edu.ph/index.php/pmr/article/download/308/307 · OA-PDF: YES (PMR open journal). Relevance **3/5**. Findings: tests PSE integration/cointegration with global & regional markets; degree of segmentation. Why it matters: integration level governs how exogenous (push-driven) foreign flows are — high segmentation ⇒ flow shocks are more idiosyncratic and tradable.

12. **The Philippine Stock Exchange: Rising to New Heights** — Nomura Foundation (Journal of Capital Markets / *Nomura Journal of Asian Capital Markets*) — 2018. Link: https://www.nomurafoundation.or.jp/wordpress/wp-content/uploads/2018/02/NJ_2018Spring_p19_Philippines.pdf · OA-PDF: YES. Relevance **3/5**. Findings: institutional review of PSE structure, foreign participation, liquidity, listings, and reforms. Why it matters: best concise market-microstructure primer on the PSE for a foreign investor.

13. **Macroeconomic estimation / VECM of PSEi and the peso-dollar rate** (Philippine stock-return ↔ exchange-rate dynamics) — multiple PH-journal studies — 2016-2024 — *Philippine EJournals / Bedan Research Journal / RG preprints*. Representative: https://www.researchgate.net/publication/301822200_Macroeconomic_Estimation_of_Selected_Philippine_Stock_Market_Indices · OA-PDF: YES (ResearchGate, author-posted). Relevance **3/5**. Findings: PSEi↔USD/PHP correlation ≈ -0.56; VECM unidirectional causality **peso-dollar → PSEi volatility**. Why it matters: quantifies the FX→equity-vol leg, complementing French-Vishwakarma's flow→FX leg.

14. **Cross-border capital flows and FX-market stability / debt-flow exchange-rate dynamics (EM panel incl. PHL)** — Nguyen (2024) "Exchange rate dynamics of emerging and developing economies: not all capital flows are alike" — 2024 — *International Journal of Finance & Economics*. Link: https://onlinelibrary.wiley.com/doi/10.1002/ijfe.2724 · OA-PDF: PAYWALLED (Wiley). Relevance **2/5**. Findings: disaggregates flow types' FX impact across EM/DE incl. PHL; portfolio/debt vs FDI heterogeneity. Why it matters: cross-checks Jongwanich-Kohpaiboon's "composition matters" result with a newer, broader panel.

15. **Foreign Exchange Interventions, Capital Outflows, and Financial Vulnerabilities — companion / BIS note on FX intervention effectiveness (Philippines)** — BSP — *BIS Papers No. 73* (country note). Link: https://www.bis.org/publ/bppdf/bispap73s.pdf · OA-PDF: YES (BIS). Relevance **2/5**. Findings: short central-bank note on PHL intervention tactics (no pre-announcement, pre-emptive smoothing). Why it matters: documents the intervention reaction function the algo must condition on when reading PHP responses to flows.

---

## 5. ScienceDirect / paywalled queue

Papers to retrieve via institutional/ScienceDirect/publisher access (full text not openly available):

- **French & Vishwakarma (2013)**, *Studies in Economics and Finance* 30(1):4-21 — Emerald paywall — DOI 10.1108/10867371311300919. (HIGHEST priority — core flow-microstructure paper.)
- **Jongwanich & Kohpaiboon (2013)**, *Journal of Asian Economics* 24:138-146 — ScienceDirect S1049007812000942 (SSRN preprint 1677765 may substitute).
- **Bathia, Demirer, Ferrer & Raheem (2023)**, *JIMF* 139:102842 — ScienceDirect S0261560623001493.
- **Nguyen (2024)**, *Int. J. Finance & Economics*, doi:10.1002/ijfe.2724 — Wiley paywall.
- **"A multi-dimensional financial development index for the Philippines" (2024)** — ScienceDirect S266614382400036X (confirm OA status).
- (Verify open status / final volume-page for the Cogent 2018 and PMR integration papers before citing in production.)
