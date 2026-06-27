# China (CHN) — Gravity Country Dossier

> Scope: China-specific capital-flow microstructure, foreign-flow data plumbing, empirical drivers, and the best country-specific studies. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF theory, order-flow theory) lives in the global clusters and is deliberately NOT repeated here.

China is the single most idiosyncratic node in the Gravity universe: the *only* large EM where the foreign access channel itself (Stock Connect / Bond Connect) **publishes a clean, daily, exchange-level foreign net-buy series**. This makes China the highest-signal flow laboratory in the book — the "northbound" number is the closest thing to a directly-observed foreign-flow ground truth anywhere in EM. The cost: a quasi-closed capital account, a dual onshore/offshore currency, and heavy state intervention that breaks naive arbitrage logic.

---

## 1. Market structure (foreigner view)

### FX — convertibility & regime
- **Dual currency, one country.** The renminbi trades as two prices: **CNY (onshore)** and **CNH (offshore, mostly Hong Kong)**. Capital controls segment them; they co-move tightly when both markets are open but can deviate (the **CNY–CNH basis**) on stress and policy news.
- **CNY regime = managed float against a basket.** The PBoC sets a **daily central parity ("fix")** each morning; onshore spot may trade within a **±2% band** around the fix. The fix itself embeds a "counter-cyclical factor" and basket reference, so it is a *policy variable*, not a market clear. Heavy, opaque intervention (incl. via state banks and the CNH market) is routine.
- **CNH floats freely** (no band, no central parity) and is the venue where offshore sentiment and arbitrage pressure express first — CNH typically *leads* CNY into stress. **Deliverable CNH forwards** trade in HK; an **NDF** market also exists, historically the offshore hedging tool before CNH deepened.
- **Capital account = largely closed** for residents; foreigners access portfolio assets only through *walled* channels (Connect schemes, QFII/RQFII, CIBM Direct). There is no free convertibility for portfolio capital outside these quotas/registrations.

### Equity — foreign access, limits, index, size
- **Two share universes:** onshore **A-shares** (Shanghai SSE + Shenzhen SZSE, RMB-denominated) and offshore **H-shares / Red chips / China ADRs** (Hong Kong + US). A foreigner's "China equity" exposure depends heavily on which universe.
- **Main onshore access channel = Stock Connect** (Shanghai-HK since Nov 2014; Shenzhen-HK since Dec 2016). Foreigners buy A-shares **Northbound**; mainland investors buy HK shares **Southbound**. **Aggregate quota abolished, daily quota expanded** (currently RMB 52bn/day per direction since 2018). This is the dominant, most-watched foreign channel.
- **Legacy channel = QFII / RQFII.** Introduced 2002 (QFII) and 2011 (RQFII). **Investment quotas abolished September 2019** (SAFE) — foreigners now register rather than apply for a cap. Connect remains the high-frequency, observable channel; QFII/RQFII is custody-heavier and less transparent.
- **Foreign-ownership limits:** single foreign investor capped at **10%** of a single A-share; **all foreign investors combined capped at 30%** of a single A-share. Connect-eligible-universe and these caps gate how much flow can actually land.
- **Main indices:** **CSI 300** (onshore large-cap benchmark; the A-share index), **SSE Composite**, **Shenzhen Component / ChiNext**; offshore: **Hang Seng / HSCEI**, **MSCI China**. A-shares were phased into **MSCI Emerging Markets** from June 2018 (partial inclusion factor; capped well below full weight).
- **Size:** Onshore A-share market cap is among the world's largest (broadly USD ~9–11tn range across SSE+SZSE, time-varying). Foreign ownership of A-shares remains **low (~3–5% of free float)** despite the size — i.e., flow is *marginal but price-setting at the margin*.

### Government bonds — foreign access, index membership, foreign share
- **Access channels:** **Bond Connect (Northbound, since July 2017)** via Hong Kong, and **CIBM Direct** (direct interbank bond market access). Foreigners trade **CGBs (China Government Bonds)** and policy-bank bonds in the China Interbank Bond Market (CIBM), where the bulk of govvies sit.
- **Index membership — all three majors now include China:**
  - **Bloomberg Barclays Global Aggregate** (phased in from April 2019).
  - **JPMorgan GBI-EM** (phased in from Feb 2020).
  - **FTSE Russell WGBI** (phased in over 36 months from **Oct 2021**, completed **Oct 2024**). China is now the **second-largest WGBI market** (~RMB 21.2tn, 81 bonds at completion), having overtaken Japan.
- **Foreign holding share of CGBs:** historically low; rose with index inclusion to roughly **~9–11% of CGBs** at peak, then **fell back** through 2022–2024 as the **China–US yield spread inverted** (US yields rose above China's), draining the carry. Foreign share of the *total* onshore bond market is low single digits.

---

## 2. Foreign-flow data sources

China is unusually rich because the *access channel itself is a published meter*. Best-to-worst by signal quality for our algo:

1. **HKEX Stock Connect Northbound daily statistics — THE flagship flow series.**
   - Publisher: **Hong Kong Exchanges (HKEX)** + Shanghai/Shenzhen exchanges.
   - URL: `https://www.hkex.com.hk/Mutual-Market/Stock-Connect/Statistics/Historical-Daily?sc_lang=en`
   - Daily **Northbound buy / sell / net-buy turnover** (RMB), per market (SH + SZ), updated every trading day; quota-balance updated intraday. This is the cleanest directly-observed foreign equity flow in EM. **Note:** after Aug 2024, real-time *intraday* northbound flow was discontinued; daily aggregates remain.
   - Stock-level **northbound holdings** (shares & value per stock) are also published — enables the "smart money" holding-ratio studies below.

2. **Bond Connect / CIBM foreign-holdings — the bond-flow meter.**
   - Publishers: **Bond Connect Company / HKEX** (monthly turnover, investor counts) and **China Central Depository & Clearing (CCDC / ChinaBond)** + **Shanghai Clearing House (SHCH)** for custody-level foreign holdings of CGBs/policy bonds.
   - PBoC also reports aggregate foreign holdings of the interbank bond market (monthly).
   - URLs: `https://www.chinabond.com.cn` (custody data, CN), `https://www.pbc.gov.cn/en/` (aggregates), Bond Connect monthly reviews via HKEX.

3. **SAFE / PBoC Balance-of-Payments & portfolio-investment stats.**
   - Publisher: **State Administration of Foreign Exchange (SAFE)** + **PBoC**.
   - Quarterly BoP, monthly FX settlement/sales by banks (a proxy for net FX flow pressure), and the IIP. Lower frequency, broader scope. URL: `https://www.safe.gov.cn/en/`.

4. **US-listed single-country ETF flows (offshore proxy / sentiment).**
   - **MCHI** (iShares MSCI China — broad, incl. HK + ADRs), **FXI** (iShares China Large-Cap — H-shares), **ASHR** (Xtrackers Harvest CSI 300 — pure onshore A-shares), **KWEB** (KraneShares internet), **CNYA** (iShares MSCI China A). ETF creation/redemption flows are a fast offshore read on foreign appetite, **distinct** from the onshore Connect number — useful for cross-checking risk-on/off vs. genuine onshore positioning.

5. **EPFR** fund-flow aggregates (commercial) for China-dedicated/EM funds — used widely by the sell-side ("Decoding China Fund Flows"), paywalled.

**For Gravity:** the **HKEX northbound daily net-buy** is the primary Y-driver signal; **Bond Connect / ChinaBond foreign holdings** for the rates leg; **CNY–CNH basis + the China–US 10y spread** as the FX-leg state variables; **ETF flows (FXI/MCHI/ASHR)** as the offshore confirmation channel.

---

## 3. Country-specific drivers

What empirically moves China foreign flows / FX / yields / equities:

- **China–US 10y yield spread = the master switch for bond flows and CNY.** When the spread is **positive and wide**, carry pulls foreign inflows into CGBs and supports CNY; when it **inverts** (as 2022–2024, US > China), foreigners *cut* CGB holdings and CNY weakens. The CGB 10y is now tightly co-moved with the US 10y — global, not just local.
- **PBoC fix / counter-cyclical factor.** The daily central parity is a *policy signal*; a stronger-than-expected fix is read as official lean-against-depreciation and moves CNH and onshore equity risk appetite. Fix surprises are a tradable event.
- **CNY–CNH basis.** Widening offshore discount (CNH weaker than CNY) signals offshore depreciation pressure / capital-outflow stress; it leads onshore moves and often precedes northbound selling.
- **Northbound flow itself is informative ("smart money").** Northbound net-buys **positively predict** connected A-share returns; foreign institutions appear to trade on fundamentals (profitability/quality) ahead of domestic retail. So the flow is both a consequence *and* a leading signal — exactly the Gravity thesis.
- **Index-inclusion mechanics.** MSCI A-share inclusion steps (2018→) and WGBI/GBI-EM bond inclusion (2019–2024) created **mechanical, scheduled passive inflows**; inclusion *announcements* produced positive abnormal returns in included/connected stocks. Rebalance dates are predictable flow events.
- **Policy/regulatory regime risk.** Crackdowns (tech/property/DELIST-risk on US ADRs), stimulus announcements, and "national team" support buying dominate sentiment and can swamp carry signals — China flow has a fat left tail driven by policy.
- **USD / global risk (DXY, Fed).** As a managed-float EM, CNY and northbound flow are sensitive to the global dollar cycle and Fed path, transmitted through the yield spread and risk appetite.
- **Domestic retail dominance + foreign marginal pricing.** A-shares are retail-dominated and momentum-prone; foreigners are a small but *informed, stabilising* share — local-investor **mimicry** of foreign trades amplifies the price impact of northbound flow.

---

## 4. Key papers

1. **The offshore renminbi exchange rate: Microstructure and links to the onshore market**
   - Authors: Yin-Wong Cheung, Dagfinn Rime · Year: 2014 · Venue: Journal of International Money & Finance (v44)
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0261560614000898 · PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Findings: (a) CNH has become an influential driver of the onshore CNY; (b) CNH order flow has significant price-impact and conveys information; (c) the CNH–CNY relationship is asymmetric and time-varying.
   - Why it matters: foundational microstructure for the FX leg — tells us CNH leads and order flow is priced, so the offshore basis is a usable state variable.

2. **Smart money or chasing stars: Evidence from northbound trading in China**
   - Authors: Cunfei Liao, Guohao Tang, Xiaoying (Cynthia) Xu · Year: 2024 · Venue: International Journal of Finance & Economics (29(2), 1781–1803)
   - Link: https://onlinelibrary.wiley.com/doi/10.1002/ijfe.2751 · SSRN working version (likely OA PDF): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4097235 ; mirror PDF: https://www.cfrn.com.cn/uploads/fileupload/69c30119c60e4d8f963a3bd83f63e95d/paper/82ede49912a245c7a4a538c2074e3fae.pdf
   - Relevance: 5/5
   - Findings: (a) northbound "abnormal holding value ratio" (AHVR) positively predicts future A-share returns; (b) the signal ties to firm quality/profitability — foreigners learn fundamentals before investing; (c) premium is larger where analyst attention is high and retail (behavioral) attention is low.
   - Why it matters: direct evidence northbound flow is a *leading* return signal — the core of trading the price consequence of foreign flow.

3. **Cross-border equity flows and information transmission: Evidence from Chinese stock markets**
   - Authors: (Chinese stock-connect authors) · Year: 2023 · Venue: Journal of International Financial Markets, Institutions & Money
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443123000239 · PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Findings: (a) northbound trades significantly and positively predict returns of connected stocks; (b) flows are *informed* (carry firm-specific information); (c) information transmits from foreign to domestic investors.
   - Why it matters: confirms the flow→return causal channel with information transmission — the mechanism our algo exploits.

4. **Implicit barriers, market integration and asset prices: Evidence from the inclusion of China A-shares in MSCI global indices**
   - Authors: (MSCI-inclusion authors) · Year: 2024 · Venue: Journal of International Financial Markets, Institutions & Money
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443124000647 · PAYWALLED (ScienceDirect)
   - Relevance: 5/5
   - Findings: (a) MSCI inclusion produced positive abnormal returns for included stocks; (b) revaluation proportional to firm market risk; (c) better transparency/liquidity strengthen the repricing.
   - Why it matters: quantifies the price impact of *scheduled passive* foreign inflows — tradable around inclusion/rebalance dates.

5. **Do foreign investors affect the volatility of local currency bond prices? Empirical evidence from China**
   - Authors: (China bond-market authors) · Year: 2023 · Venue: (PMC open-access; finance/econ journal)
   - Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC10250753/ · OA (PMC full text)
   - Relevance: 5/5
   - Findings: (a) foreign participation raises CGB-price volatility at the early opening stage; (b) once price discovery and infrastructure mature, foreign presence stabilises yields; (c) policy-sensitive bonds are more affected by international capital flows.
   - Why it matters: characterises the bond leg — foreign flow's effect on CGB yields is regime-dependent (destabilising early, stabilising later).

6. **Compass guided: Northbound capital flow and investment clustering in China**
   - Authors: (northbound-clustering authors) · Year: 2025 · Venue: Journal of International Money & Finance (v153)
   - Link: https://ideas.repec.org/a/eee/jimfin/v153y2025ics0261560625000403.html · PAYWALLED (ScienceDirect/Elsevier)
   - Relevance: 4/5
   - Findings: (a) northbound flow exhibits clustering/herding into specific stocks; (b) clustering carries information about subsequent performance; (c) domestic investors follow the cluster.
   - Why it matters: cross-sectional structure of northbound flow — where the flow concentrates is itself a signal for position selection.

7. **The value of information in China's connected market**
   - Authors: (connected-market authors) · Year: 2024 · Venue: Pacific-Basin Finance Journal
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927539824000616 · PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Findings: (a) Connect access improves information efficiency of A-shares; (b) foreign-informed trading reduces price synchronicity; (c) value of information is higher in Connect-eligible names.
   - Why it matters: confirms the Connect channel sharpens price discovery — flow signal is cleaner in eligible universe.

8. **Foreign investor trading, local investor mimicry and stock price volatility**
   - Authors: (foreign-mimicry authors) · Year: 2025 · Venue: Pacific-Basin Finance Journal
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X25002124 · PAYWALLED (ScienceDirect)
   - Relevance: 4/5
   - Findings: (a) local investors mimic foreign (northbound) trades; (b) mimicry amplifies the price impact of foreign flow; (c) net effect on volatility depends on flow direction and intensity.
   - Why it matters: explains *why* small foreign flow has outsized price impact in retail-dominated A-shares — amplification via local mimicry.

9. **BIS Working Paper No. 492 — Assessing the CNH–CNY pricing differential**
   - Authors: (BIS authors) · Year: 2015 · Venue: BIS Working Papers (No. 492)
   - Link: https://www.bis.org/publ/work492.pdf · OA (BIS PDF)
   - Relevance: 4/5
   - Findings: (a) decomposes the CNH–CNY basis into capital-control and risk components; (b) basis widens with depreciation pressure and offshore liquidity stress; (c) arbitrage is bounded by permitted-transaction channels.
   - Why it matters: gives a usable decomposition of the FX basis state variable that gates onshore equity/bond flow.

10. **The impact of offshore exchange rate expectations on onshore exchange rates: The case of Chinese RMB**
    - Authors: (offshore-expectations authors) · Year: 2020 · Venue: Journal of International Money & Finance (S1062940820302321 — North American Journal of Economics & Finance per locator)
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S1062940820302321 · PAYWALLED (ScienceDirect)
    - Relevance: 4/5
    - Findings: (a) offshore (CNH) expectations Granger-cause onshore CNY moves; (b) transmission strengthens in stress periods; (c) policy events reset the lead-lag.
    - Why it matters: empirical lead-lag — CNH expectations are a leading indicator for onshore FX and, downstream, northbound flow.

11. **MSCI index inclusion and price efficiency: evidence from China**
    - Authors: (price-efficiency authors) · Year: 2024 · Venue: International Review of Financial Analysis
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S1057521924002606 · PAYWALLED (ScienceDirect)
    - Relevance: 3/5
    - Findings: (a) inclusion improves price efficiency of included A-shares; (b) reduces price-delay measures; (c) effect concentrated in liquid names.
    - Why it matters: inclusion-driven foreign flow makes prices more efficient → cleaner flow→price mapping post-inclusion.

12. **Northbound capital flows and A-share returns: Time-varying dependence and feedback effects**
    - Authors: (time-varying-dependence authors) · Year: 2026 (in press) · Venue: International Review of Financial Analysis
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S1057521926000827 · PAYWALLED (ScienceDirect)
    - Relevance: 4/5
    - Findings: (a) dependence between northbound flow and A-share returns is time-varying (regime-dependent); (b) feedback runs both ways — returns also attract flow; (c) tail dependence strengthens in crises.
    - Why it matters: warns that the flow→return relationship is *state-dependent* — our model needs regime conditioning, not a static beta.

13. **Spillover effects of MSCI inclusion announcement: Evidence and implications from China**
    - Authors: (spillover authors) · Year: 2024 · Venue: Pacific-Basin Finance Journal
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S0927538X24003342 · PAYWALLED (ScienceDirect)
    - Relevance: 3/5
    - Findings: (a) positive revaluation spills to stocks *connected* to included names; (b) no effect on unconnected stocks; (c) spillover attributed to lower implicit barriers.
    - Why it matters: flow-event price impact is networked — connected-but-unincluded names also move, expanding the tradable set.

---

## 5. ScienceDirect / paywalled queue

These are confirmed real but behind publisher paywalls (ScienceDirect/Elsevier/Wiley) — fetch via institutional access or check for SSRN/RePEc preprints:

- Cheung & Rime (2014), *Offshore RMB microstructure*, JIMF — https://www.sciencedirect.com/science/article/abs/pii/S0261560614000898
- *Cross-border equity flows and information transmission* (2023), JIFMIM — https://www.sciencedirect.com/science/article/abs/pii/S1042443123000239
- *Implicit barriers... MSCI A-share inclusion* (2024), JIFMIM — https://www.sciencedirect.com/science/article/abs/pii/S1042443124000647
- *Compass guided: Northbound capital flow and investment clustering* (2025), JIMF v153 — https://ideas.repec.org/a/eee/jimfin/v153y2025ics0261560625000403.html
- *The value of information in China's connected market* (2024), PBFJ — https://www.sciencedirect.com/science/article/abs/pii/S0927539824000616
- *Foreign investor trading, local investor mimicry and stock price volatility* (2025), PBFJ — https://www.sciencedirect.com/science/article/abs/pii/S0927538X25002124
- *Impact of offshore exchange rate expectations on onshore* (2020), NAJEF — https://www.sciencedirect.com/science/article/abs/pii/S1062940820302321
- *MSCI index inclusion and price efficiency* (2024), IRFA — https://www.sciencedirect.com/science/article/abs/pii/S1057521924002606
- *Northbound capital flows and A-share returns: time-varying dependence* (2026), IRFA — https://www.sciencedirect.com/science/article/abs/pii/S1057521926000827
- *Spillover effects of MSCI inclusion announcement* (2024), PBFJ — https://www.sciencedirect.com/science/article/abs/pii/S0927538X24003342
- *Smart money or chasing stars* (2024), IJFE — https://onlinelibrary.wiley.com/doi/10.1002/ijfe.2751 (Wiley; SSRN preprint is OA)

**Confirmed OA full-text (no paywall):**
- BIS WP 492, *CNH–CNY pricing differential* (2015) — https://www.bis.org/publ/work492.pdf
- *Do foreign investors affect the volatility of local currency bond prices? China* (2023) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10250753/
- *Smart money or chasing stars* SSRN preprint — https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4097235 (and CFRN mirror PDF)
