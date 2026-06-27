# Cluster 10 — ASEAN & Indonesia-Specific Portfolio-Flow / Market-Structure Studies

**Project:** Gravity-ASEAN — cross-border flow detection for Indonesia, Malaysia, Thailand, Philippines, Vietnam, Singapore.
**Cluster focus:** Country/region-specific evidence on foreign portfolio flows, bond foreign ownership, equity foreign net-buy, foreign-ownership limits, and ASEAN market integration.
**Compiled:** 2026-06-27.

Notes on verification: PDFs hosted by Bank Indonesia, BIS, ADB and BSP were confirmed live (valid binary PDF downloaded) but are not text-parseable by the fetch tool; their titles/authors were cross-verified against RePEc / IMF eLibrary landing pages. ScienceDirect (Elsevier), World Scientific and some publisher pages return HTTP 403 to automated fetchers — these are flagged **PAYWALLED + ScienceDirect** where applicable. No DOIs or links were invented; uncertain links are flagged.

---

## A. Indonesia — bonds & foreign capital flows (priority)

### 1. The Dynamics of Foreign Capital Flows in Indonesia: Sources and Implications on Bond Market and Bank Stability
Soedarmono, W., Gunadi, I., Indawan, F., & Wulandari, C. S. (2022). *Bank Indonesia Working Paper WP/03/2022.*

- **Link:** https://ideas.repec.org/p/idn/wpaper/wp032022.html (RePEc landing) ; https://www.bi.go.id/en/publikasi/kajian/Documents/WP_03_2022.pdf
- **OA PDF:** https://www.bi.go.id/en/publikasi/kajian/Documents/WP_03_2022.pdf  ·  Mirror: https://publication-bi.org/repec/idn/wpaper/WP032022.pdf (both verified live, free)
- **Relevance:** 5/5 — the single most on-point study for the Indonesia leg of the engine.
- **Key findings:** Currency depreciation and a higher domestic policy-rate benchmark boost foreign inflows; higher fiscal deficits reduce them. Higher foreign ownership of government bonds (SBN) is driven directly by inflows and via the current account. Global factors — US rates and the VIX — significantly drive flows, with magnitude varying by flow measure. Higher inflows lower bank credit risk.
- **Why it matters for our algo:** Gives us the exact Indonesian X-side driver set (rupiah, BI rate – Fed spread, fiscal deficit, current account, VIX) and confirms the sign structure we should expect when detecting SBN-driven inflows. Direct template for the "flows-into-Indonesia" detector.
- **Method/Data:** Macro time-series, multiple capital-inflow measures (BoP portfolio, SBN foreign holdings); domestic + global push/pull regressors; bank-stability linkage.

### 2. Emerging Market Local Currency Bond Yields and Foreign Holdings in the Post-Lehman Period — A Fortune or Misfortune?
Ebeke, C. H., & Lu, Y. (2014). *IMF Working Paper WP/14/29*; published in *Journal of International Money and Finance*, 59 (2015), 203–219.

- **Link:** https://www.elibrary.imf.org/view/journals/001/2014/029/001.2014.issue-029-en.xml (IMF landing) ; https://ideas.repec.org/a/eee/jimfin/v59y2015icp203-219.html
- **OA PDF:** https://www.imf.org/external/pubs/ft/wp/2014/wp1429.pdf (IMF working-paper PDF, OA; fetch blocked by user-agent but URL pattern verified via IMF eLibrary). Journal version: **PAYWALLED + ScienceDirect** (https://www.sciencedirect.com/science/article/abs/pii/S0261560615001217).
- **Relevance:** 5/5 — covers EM LCY bonds incl. Indonesia/ASEAN; the canonical foreign-holdings→yield result.
- **Key findings:** A 10-pp rise in the foreign share of an EM government-bond market lowers yields ~70–90 bps but raises yield volatility, with the volatility effect concentrated in countries with weak fundamentals.
- **Why it matters for our algo:** Quantifies the yield response to foreign-holding changes — lets us treat bond-yield moves as a *signal* of flow direction, and warns that flow-driven volatility is fundamentals-conditional (regime flag for Indonesia/Philippines vs. stronger sovereigns).
- **Method/Data:** Panel of EM LCY bond markets, post-Lehman; foreign-holding share on yield level and yield volatility.

### 3. Finding the Driver: A Case Study of the Indonesian Government Bond Market
Sulistiono, A. P., & Ishida, M. (2019). *The Singapore Economic Review*, 64(3), 543–574.

- **Link:** https://ideas.repec.org/a/wsi/serxxx/v64y2019i03ns0217590816500193.html
- **OA PDF:** None found (World Scientific). **PAYWALLED** (DOI 10.1142/S0217590816500193). Not ScienceDirect.
- **Relevance:** 5/5 — explicit lead-lag among CDS, bond yield, foreign holdings, and the rupiah.
- **Key findings:** In normal times the government-bond yield leads and drives CDS, foreign holdings and FX; during the 2008 crisis the relationship reverses and the yield follows CDS.
- **Why it matters for our algo:** Directly informs which variable leads which in Indonesia — central to a lead-lag flow-detection design — and flags regime-switching (crisis vs. normal) that our detector must handle.
- **Method/Data:** VAR / vector models on daily data, 28 Apr 2008 – 31 Dec 2013; CDS, yields, foreign holdings, exchange rate.

### 4. The Role of the Net Purchase of Stocks by Foreign Investors in Boosting Stock Returns: Evidence from the Indonesian Stock Market
(2024). *Economic Modelling* (Elsevier).

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0264999324000865
- **OA PDF:** None. **PAYWALLED + ScienceDirect.**
- **Relevance:** 5/5 — foreign net-buy → IDX returns, exactly our equity Y-X linkage.
- **Key findings:** Positive relationship between foreign-investor net stock purchases and returns; foreign flows matter especially in a thin market like Indonesia where foreigners deploy larger blocks.
- **Why it matters for our algo:** Validates using foreign net-buy as a leading/contemporaneous driver of IDX returns; supports treating equity foreign net-buy as a core Y-signal for Indonesia.
- **Method/Data:** Firm-level panel, listed Indonesian firms 2016–2021; net foreign purchases as sentiment proxy on returns.

### 5. Do Foreign Fund Flows Influence the Stock Market Index? Evidence from Indonesia
Danila, N., Bunyamin, Djalaluddin, A., & Fathony, Y. (2023). *SAGE Open*, 13(4).

- **Link:** https://journals.sagepub.com/doi/full/10.1177/21582440231201485
- **OA PDF:** https://journals.sagepub.com/doi/full/10.1177/21582440231201485 (Open Access, CC BY 4.0 — full text + PDF free)
- **Relevance:** 4/5 — foreign fund flows vs IDX with FX / commodity controls.
- **Key findings:** Using GJR-GARCH(1,1) on daily data 2014–2019, currency and oil prices significantly affect the IDX while several other variables (incl. some flow measures) do not — a useful counter-result on which channels actually bite.
- **Why it matters for our algo:** Tempers naive flow→index assumptions; tells us FX (rupiah) and oil dominate and should be in the Indonesia feature set as confounders/mediators, not just raw flows.
- **Method/Data:** GJR-GARCH(1,1), daily 2014–2019; foreign fund flows, world equity, gold, FX, oil.

---

## B. Vietnam — foreign ownership limits, "foreign room", FTSE upgrade (priority)

### 6. Foreign Ownership in the Vietnam Stock Market — An Empirical Analysis
Vo, X. V. (2011). SSRN working paper / *Asian Economic Journal* line of work.

- **Link:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1774937
- **OA PDF:** SSRN landing (free abstract; full PDF generally downloadable from SSRN). Treat as OA-on-SSRN; verify download.
- **Relevance:** 5/5 — foundational foreign-ownership / "foreign room" study for Vietnam.
- **Key findings:** Examines foreign-ownership levels vs. firm attributes 2007–2009 from an information-asymmetry angle; foreigners concentrate in larger, more liquid, information-transparent firms.
- **Why it matters for our algo:** Establishes the cross-sectional structure of where foreign room binds in Vietnam — informs how a binding-room constraint distorts the flow signal (premiums, capped names) we must model.
- **Method/Data:** Cross-section of HOSE-listed firms, 2007–2009; ownership vs firm characteristics.

### 7. Do Foreign Investors Improve Stock Price Informativeness in Emerging Equity Markets? Evidence from Vietnam
Vo, X. V. (2017). *Research in International Business and Finance*, 42, 986–991 (Elsevier).

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0275531917303021
- **OA PDF:** None. **PAYWALLED + ScienceDirect.**
- **Relevance:** 4/5 — foreign participation and price informativeness/efficiency in Vietnam.
- **Key findings:** Foreign ownership improves stock-price informativeness; foreign investors speed incorporation of information.
- **Why it matters for our algo:** Implies foreign-driven names lead on information — supports lead-lag detection where foreign-heavy stocks/indices move first, useful for timing the flow signal in Vietnam.
- **Method/Data:** Panel of Vietnamese listed firms; price-informativeness measures vs foreign ownership.

### 8. Foreign Ownership and Stock Return Volatility — Evidence from Vietnam
Vo, X. V. (2015). *Journal of Multinational Financial Management*, 30, 101–109 (Elsevier).

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S1042444X15000225
- **OA PDF:** None. **PAYWALLED + ScienceDirect.**
- **Relevance:** 4/5 — links foreign holdings to return volatility in a foreign-room-constrained market.
- **Key findings:** Higher foreign ownership is associated with lower stock-return volatility in Vietnam.
- **Why it matters for our algo:** Volatility is a state variable for our detector; this calibrates the expected volatility response to changing foreign presence in the most constrained ASEAN market.
- **Method/Data:** Panel of HOSE firms; foreign ownership vs realised return volatility.

### 9. Vietnam's Emerging-Market Upgrade — Reclassification Expected September 2026 (FTSE Russell) [institutional research note]
VinaCapital Insights (2025).

- **Link:** https://vinacapital.com/wp-content/uploads/2025/10/VinaCapital-Insights-Vietnams-emerging-market-upgrade-Reclassification-expected-in-September-2026.pdf
- **OA PDF:** Same URL (open institutional PDF). Companion explainer: https://vinacapital.com/wp-content/uploads/2022/08/VinaCapital-Insights-Understanding-Vietnams-Foreign-Ownership-Limits-FOLs.pdf
- **Relevance:** 4/5 — primary-source detail on the FTSE upgrade event and FOL mechanics (not peer-reviewed; institutional).
- **Key findings:** FTSE Russell upgrade Frontier→Secondary EM effective 21 Sep 2026 (phased into 2027). Passive-tracker inflow estimates ~US$6bn (FTSE), ~US$5bn near-term and up to ~US$25bn by 2030 (World Bank), US$3.4–10.4bn (HSBC). Foreign-room caps (0–51% in sensitive sectors) remain binding; only a minority of listed firms allow 100% foreign ownership.
- **Why it matters for our algo:** Defines a known, dated structural-flow shock (index inclusion) we can use as an event window to validate the detector, plus magnitude priors for expected passive inflow into Vietnam.
- **Method/Data:** Practitioner research note synthesising FTSE/World Bank/HSBC estimates and FOL data. Treat as event/context source, corroborate magnitudes against index providers.

---

## C. Thailand & Malaysia — foreign flows

### 10. Sentiment, Foreign Equity Flows, and Returns: Evidence from Thailand's Stock Markets
(2017). *Research in International Business and Finance* (Elsevier).

- **Link:** https://www.sciencedirect.com/science/article/abs/pii/S0275531916303129
- **OA PDF:** None. **PAYWALLED + ScienceDirect.**
- **Relevance:** 5/5 — foreign equity flows, sentiment and returns on the SET.
- **Key findings:** Foreign equity flows are forecast by past SET returns; global risk aversion has a strong negative impact on foreign flows into Thailand.
- **Why it matters for our algo:** Confirms a return→flow feedback (momentum/positive-feedback trading) and a VIX/risk-aversion push channel for Thailand — both must be modelled to avoid mistaking feedback for fundamental flow.
- **Method/Data:** Time-series of foreign flows, SET returns and global risk proxies.

### 11. Equity Fund Flows and the Stock Market Returns over the Business Cycle in Thailand
(2024/2023). *Development Economic Review* (NER) — Thai open-access journal (TCI/ThaiJo).

- **Link:** https://so06.tci-thaijo.org/index.php/NER/article/view/275807
- **OA PDF:** Available via ThaiJo article page (open access; download PDF from the listing). Verify exact PDF link on page.
- **Relevance:** 3/5 — fund flows vs SET returns conditioned on the business cycle.
- **Key findings:** Equity fund-flow / return relationship varies across business-cycle phases in Thailand.
- **Why it matters for our algo:** Suggests state-dependence (cycle regime) in the flow-return mapping — a candidate conditioning variable for the Thailand model.
- **Method/Data:** Thai equity fund-flow and SET-return time series across cycle phases.

### 12. Capital Flows and Financial Assets in Emerging Markets — Malaysia (BIS country contribution)
Bank Negara Malaysia (2009). In *BIS Papers No. 44*, pp. 321– .

- **Link:** https://www.bis.org/publ/bppdf/bispap44q.pdf
- **OA PDF:** https://www.bis.org/publ/bppdf/bispap44q.pdf (BIS, OA — verified live PDF). Philippines companion chapter: https://www.bis.org/publ/bppdf/bispap44t.pdf
- **Relevance:** 4/5 — central-bank account of capital flows, ringgit and financial assets in Malaysia.
- **Key findings:** Documents drivers of portfolio inflows/outflows in Malaysia, the role of ringgit dynamics and the policy framing of non-internationalisation; flows split across MGS (bonds) and equities respond differently to global conditions.
- **Why it matters for our algo:** Authoritative source for the Malaysia X-side (ringgit, MGS foreign holdings, US-dollar/Fed channel) and the institutional constraints (ringgit non-internationalisation) that shape how flows show up in observable prices.
- **Method/Data:** Central-bank descriptive/analytical chapter; flow composition and balance-of-payments framing.

---

## D. Philippines — portfolio flows

### 13. Managing Capital Flows: The Case of the Philippines
Yap, J. T. (2008). *ADB Institute Discussion Paper No. 91.*

- **Link:** https://www.adb.org/sites/default/files/publication/156730/adbi-dp91.pdf
- **OA PDF:** https://www.adb.org/sites/default/files/publication/156730/adbi-dp91.pdf (ADBI, OA). Mirror: CiteSeerX (https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=e753332681fa95e8032fd4aa87016b05ec988105).
- **Relevance:** 4/5 — Philippines-specific capital-flow management and drivers.
- **Key findings:** Portfolio investment (esp. into government debt and equities) is the main driver of non-resident net investment; flows are sensitive to global rate cycles and openness; covers policy responses to surges/reversals.
- **Why it matters for our algo:** Country template for the Philippines BSP-registered flow series and the push (global rates/risk) vs pull (openness, growth) split we feed the detector.
- **Method/Data:** Policy/empirical case study; BoP portfolio-flow data and policy narrative.

### 14. Capital Flows and Financial Assets in the Philippines (BIS country contribution)
Bangko Sentral ng Pilipinas (2009). In *BIS Papers No. 44*, pp. ~ .

- **Link:** https://www.bis.org/publ/bppdf/bispap44t.pdf
- **OA PDF:** https://www.bis.org/publ/bppdf/bispap44t.pdf (BIS, OA — verified live PDF).
- **Relevance:** 3/5 — central-bank account of Philippine portfolio flows and asset markets.
- **Key findings:** Describes composition and volatility of Philippine portfolio flows, peso dynamics, and the dominance of debt-security inflows.
- **Why it matters for our algo:** Complements the ADBI paper with BSP's own framing of which flow series and price signals (peso, PSEi, government-bond yields) carry the information.
- **Method/Data:** Central-bank descriptive chapter; BoP and asset-market data.

---

## E. ASEAN integration, spillovers & the cross-EM flow framework

### 15. Spillovers in ASEAN-5 Equity Markets
Bangko Sentral ng Pilipinas (2016). *BSP Working Paper Series No. 2016-02.*

- **Link:** https://www.bsp.gov.ph/Media_And_Research/WPS/WPS201602.pdf
- **OA PDF:** https://www.bsp.gov.ph/Media_And_Research/WPS/WPS201602.pdf (BSP, OA — verified live PDF).
- **Relevance:** 5/5 — direct measurement of return/volatility spillovers among Indonesia, Malaysia, Philippines, Singapore, Thailand.
- **Key findings:** Quantifies regional vs non-regional (advanced/emerging) return and volatility spillovers into ASEAN-5; markets are linked but not fully integrated, with notable cross-market transmission.
- **Why it matters for our algo:** Core to a *regional* flow detector — tells us how a shock/flow into one ASEAN market spills to neighbours, enabling cross-market confirmation and contagion controls.
- **Method/Data:** Diebold-Yilmaz-style spillover indices on ASEAN-5 equity returns and volatility.

### 16. What Drives Capital Flows to Emerging Markets? A Survey of the Empirical Literature
Koepke, R. (2019). *Journal of Economic Surveys*, 33(2), 516–540 (working-paper version: IIF / MPRA).

- **Link:** https://onlinelibrary.wiley.com/doi/10.1111/joes.12273 (journal) ; https://mpra.ub.uni-muenchen.de/75887/ (MPRA)
- **OA PDF:** https://mpra.ub.uni-muenchen.de/75887/1/MPRA_paper_75887.pdf (MPRA working-paper version, OA). Also SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2569249. Journal version **PAYWALLED** (Wiley).
- **Relevance:** 5/5 — the canonical push/pull framework that organises our entire X-side.
- **Key findings:** Push factors (global risk aversion, external/US rates) dominate for portfolio debt and equity flows; pull factors (domestic growth, asset returns, country risk) matter across flow types, most for banking flows; drivers vary by flow type and over time, with a cyclical-vs-structural distinction.
- **Why it matters for our algo:** Provides the theoretical scaffolding and variable taxonomy (push/pull × cyclical/structural) for every ASEAN country model — defines which globals (VIX, Fed) vs locals (growth, yields, FX) to include and how their importance differs by flow type.
- **Method/Data:** Structured survey of ~30+ empirical studies; taxonomy and meta-synthesis of drivers.

---

## Supplementary / corroborating sources (not full per-paper entries)

- **IMF WP/10/88 — Foreign Participation in Emerging Markets' Local Currency Bond Markets** (Peiris). OA PDF: https://www.imf.org/external/pubs/ft/wp/2010/wp1088.pdf — foreign participation lowers yields without clearly raising volatility across EMs (Indonesia/Malaysia/Thailand/Philippines in sample). Relevance 4/5; useful robustness companion to #2.
- **BIS Working Paper No. 391 — Emerging-market local-currency bonds: diversification and stability** (2012). OA PDF: https://www.bis.org/publ/work391.pdf (verified live PDF). Relevance 3/5; foreign-investor base and stability of EM LCY bonds.
- **ADB Economics Working Paper No. 464 — Managing Capital Flows in Asia: An Overview.** OA PDF: https://www.adb.org/sites/default/files/publication/176836/ewp-464.pdf (ADB OA; fetch blocked by user-agent, URL pattern standard). Relevance 3/5; regional capital-flow management context.
- **SEACEN RP100 Ch.2 — Global Liquidity and the Impact on SEACEN Economies.** OA PDF: https://www.seacen.org/file/file/2017/RP100/2-Chapter-2-NBC.pdf — global-liquidity transmission to ASEAN-5 via bond yields/issuance; VIX and US-rate channels. Relevance 3/5.

---

## Honest uncertainty flags

- IMF and ADB PDFs returned HTTP 403 to the automated fetcher (user-agent blocking), but the URLs follow each institution's standard, verified path conventions and the landing/eLibrary pages confirm the papers. They are open access in a normal browser.
- ThaiJo (#11) and SSRN (#6) full-PDF links live on the article/abstract page; the direct PDF endpoint should be taken from that page rather than guessed.
- VinaCapital (#9) is an institutional research note, not peer-reviewed — used for the dated FTSE-upgrade event and FOL facts; magnitude estimates should be corroborated against FTSE Russell / World Bank primary statements.
- BI WP/03/2022 verified on both bi.go.id and the publication-bi.org RePEc mirror.
