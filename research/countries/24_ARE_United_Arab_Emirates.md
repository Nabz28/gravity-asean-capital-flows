# United Arab Emirates (ARE) — Gravity Country Dossier

> Scope: UAE-specific capital-flow microstructure + empirical literature. Global/methodology canon (push-pull, Diebold-Yilmaz, carry, ETF, order-flow theory) lives in the global clusters and is deliberately NOT repeated here.

> One-line orientation: The UAE is an oil-funded, **hard-pegged**, fully open-capital-account Gulf market. Because the AED/USD peg removes FX as a traded variable for foreigners, the Gravity flow signal here lives almost entirely in **equities** (two exchanges, ADX + DFM, plus Nasdaq Dubai) and increasingly in **USD/AED hard-currency sovereign+quasi-sovereign bonds** (EMBI, not local-currency GBI-EM). There is no domestic-currency-bond flow trade because foreigners do not need to take AED duration to access the credit.

---

## 1. Market structure (foreigner view)

**FX regime & convertibility — the defining fact.**
- The dirham (AED) has been **pegged to the USD at 3.6725 since November 1997** (de facto since 1980). The CBUAE (Central Bank of the UAE) intervenes mechanically: buys USD at 3.672 / sells at 3.673, committing to **unlimited** spot and forward USD at the peg during working hours.
- **Fully open capital account, full convertibility, NO capital controls, NO NDF market of any practical relevance.** Profit/dividend/capital repatriation is unrestricted. There is no onshore/offshore split — AED is deliverable onshore and the peg makes an offshore NDF economically pointless.
- **Implication for Gravity:** AED spot is a *near-constant*. The classic "flows → currency appreciation" leg of the algo is structurally dead in the UAE. Watch instead (a) **peg-stress proxies**: 1y AED forward points / implied yield, CBUAE FX reserves, and CDS; and (b) the **rate channel**: because of the peg, CBUAE tracks the Fed almost 1:1 (EIBOR ≈ SOFR + spread), so US monetary policy *is* UAE monetary policy. Flow pressure shows up in reserves and forward points, not in spot.

**Equities — two exchanges + a third venue.**
- **Abu Dhabi Securities Exchange (ADX)** — main index **FADGI / FTSE ADX General Index (ADI)**; dominated by banks (FAB, ADCB), energy/petchem (ADNOC complex: ADNOC Gas, ADNOC Drilling, Borouge, Fertiglobe), and IHC/Alpha Dhabi (the conglomerate that drove ADX's mega-cap inflation). ADX market cap roughly **USD 800bn–1.0tn+** range (heavily IHC-skewed).
- **Dubai Financial Market (DFM)** — main index **DFMGI**; real estate (Emaar, DAMAC), banks (Emirates NBD, DIB), utility (DEWA), logistics (Salik, Parkin). DFM is historically the more foreigner-open, more liquid-relative-to-size, more "tradeable" venue.
- **Nasdaq Dubai** — USD-denominated venue (DP World was here; also the primary sukuk/bond *listing* venue for the region).
- **Foreign ownership mechanics:** access via a **National Investor Number (NIN)** + licensed broker; no deal-by-deal consent. Each issuer sets a **Foreign Ownership Limit (FOL)** in its articles (historically 49% general, 40% for banks under the Banking Law, some sectors lower). Since ~2019–2021 a wave of issuers **raised FOLs to 100%** (Emaar, Etisalat/e&, ADNOC names, DEWA). The DFM publishes a live **Foreign Ownership table** (max permitted / actual / available) per security — this is the binding-constraint monitor a foreign buyer must watch (trading auto-blocks at the cap).
- **Index status:** UAE was **upgraded by MSCI from Frontier to Emerging Markets, effective May 2014** (announced June 2013, alongside Qatar). Initial EM weight ~0.4%. Also EM in FTSE Russell and S&P DJI. This upgrade is the single most-studied flow event in the UAE literature.

**Government bonds — hard-currency, not local-currency.**
- The flow-relevant UAE sovereign/quasi-sovereign debt is **USD-denominated** (Abu Dhabi, Dubai, plus Emirate-level and GREs like ADNOC/TAQA/DP World). **JPMorgan added GCC issuers (incl. UAE/Abu Dhabi/Dubai) to the EMBI Global / EMBI Global Diversified index family in phases Jan–Sep 2019.** By end-2021 GCC was >21% of the EMBI Global Core. UAE is **EMBI (hard-currency)**, **NOT GBI-EM** — there is essentially no foreign-held local-currency AED government bond market of index size, because the peg means foreigners take USD credit risk, not AED rate risk.
- **Local-currency program is new and mostly domestic/retail:** the Federal MoF launched AED **T-Bonds (2022)** and **Islamic T-Sukuk**, building a domestic AED yield curve; in **June 2026** the first **Sovereign Retail T-Sukuk** opened (Dh1,000 min, 4.30% 2y). Foreign holding share of AED local-currency govvies is small / not index-tracked. **Foreign-holding share of UAE govt debt: concentrated in the USD EMBI strips, not AED.**
- **Implication for Gravity:** model the UAE bond-flow leg through **EMBI hard-currency spreads + UAE/Abu Dhabi/Dubai CDS**, not through a local-bond foreign-ownership series. The "duration carry into local currency" trade does not exist here.

---

## 2. Foreign-flow data sources

Ranked by usefulness to a daily flow algo:

1. **ADX foreign net trading / ownership data** — ADX publishes investor-type breakdowns (foreign vs GCC vs local; institutional vs individual) in its monthly/annual market reports and market-data products. ADX reported foreign trading value ~AED 299bn in 2025 (~39% of total ADX turnover), up from AED 262bn in 2024 — i.e. foreigners are now ~40% of the tape. Publisher: **ADX (adx.ae)** market statistics / investor-relations downloads.
2. **DFM Foreign Ownership table** — live per-security max/actual/available foreign-ownership (historical from 5 Feb 2019) plus DFM monthly investor-category trading reports (foreign net buy/sell). This is the cleanest **binding-cap + net-flow** monitor. Publisher: **DFM (dfm.ae) → The Exchange → Statistics & Reports → Foreign Ownership**, URL: https://www.dfm.ae/the-exchange/statistics-reports/foreign-ownership
3. **iShares MSCI UAE ETF — ticker `UAE` (NASDAQ)** — the only US-listed single-country UAE ETF (BlackRock, inception 29 Apr 2014, tracks MSCI All UAE Capped, expense 0.59%). **Use its daily creation/redemption (shares-outstanding) deltas and premium/discount as a high-frequency offshore-demand proxy for UAE equity flow.** No major VanEck single-country UAE fund. (UAE also appears inside broad EM/GCC ETFs but `UAE` is the pure play.)
4. **CBUAE statistics** — FX reserves, monetary base, banking-system foreign assets/liabilities; the peg-stress and balance-of-payments monitor. Publisher: **centralbank.ae**.
5. **SCA (Securities & Commodities Authority)** — regulator; open-data reports & statistics portal (sca.gov.ae/en/open-data). Aggregate, lower-frequency.
6. **Federal MoF / DMO** — for the new AED T-Bond / T-Sukuk program issuance and (eventually) holder data. Publisher: **mof.gov.ae**.
7. **UAE BoP / IIF / IMF** — registered portfolio-flow stats at quarterly frequency (CBUAE BoP, IMF Article IV). Low frequency, for calibration not signal.

---

## 3. Country-specific drivers

What empirically moves UAE foreign flows / equities / spreads (FX is pinned, so it is largely absent):

- **Oil price (Brent) — but asymmetrically.** Unusually, several connectedness studies find the **UAE is *not* a clean oil-return taker** like the rest of the GCC: oil→equity volatility transmission is weaker for UAE and Bahrain than for Saudi/Qatar/Kuwait. UAE equities (esp. Dubai) are driven more by **real estate, tourism, re-export/trade, and as a regional safe-haven** than by direct oil beta. Abu Dhabi (ADX) carries more energy/sovereign-wealth beta than Dubai (DFM).
- **US rates / Fed (via the peg).** Because EIBOR tracks the Fed, US policy is the dominant external macro driver of UAE bank margins, real-estate financing, and EMBI spreads. A Gravity model should treat **Fed path** as a first-order UAE flow driver despite the UAE not being a carry destination (no FX appreciation, but rate-sensitive real estate + banks).
- **Index events.** The **MSCI EM upgrade (May 2014)** is the canonical passive-flow shock. FOL liberalisation (issuers moving to 100% foreign ownership, 2019–2021) is a slower-burn re-rating driver as it raises a stock's **MSCI investable weight** (foreign-inclusion-factor mechanics).
- **Geopolitics / regional risk.** Iran tensions, Gulf shipping/Strait-of-Hormuz risk, and regional wars drive sharp risk-off in UAE equities and widen CDS (2026 Iran-war episode hit DFM/ADX hard). The UAE also captures **safe-haven inflows** during regional stress and sanctions-driven capital relocation (e.g. flows into Dubai property).
- **Real estate cycle (Dubai).** DFM is structurally a real-estate / banking index; Dubai residential-price and off-plan-sales cycles lead DFM and feed foreign equity + property inflows.
- **Liquidity & concentration risk.** ADX market cap is heavily distorted by **IHC / Alpha Dhabi** mega-caps with thin free float — headline index flows can be dominated by a handful of low-float names, so foreign *net-buy of the liquid free-float subset* is the better signal than index level.
- **Herding regimes.** UAE markets herd strongly in **crash/high-volatility regimes** (regime-switching evidence), so flow signals are more reliable in calm regimes and break down in stress.

---

## 4. Key papers

> Relevance is scored for *our* purpose: detecting/trading cross-border flows. UAE-specific empirical work skews toward integration, efficiency, oil-spillover and herding rather than direct foreign-flow microstructure (a gap to exploit).

1. **Financial integration in the United Arab Emirates Stock Markets**
   - Kapar, Burcu; Olmo, Jose; Ghalayini, Rim — 2020
   - *Finance Research Letters* (Elsevier), vol. 33.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1544612319300492 · OA preprint (Soton ePrints, 403 on direct fetch but exists): https://eprints.soton.ac.uk/432700/
   - PAYWALLED (ScienceDirect); OA preprint at Southampton repository.
   - Relevance: 5/5
   - Key findings: (a) Short- and long-run predictability runs **from Dubai (DFM) indices to Abu Dhabi (ADX)** — DFM leads. (b) DFM is the more liquid, more foreigner-open venue. (c) Integration intensifies around crises (2008, Arab Spring, 2014 oil crash) and the migration of institutional/foreign investors amplifies co-movement.
   - Why it matters: Establishes **DFM-leads-ADX**, so a flow signal on Dubai should be used to anticipate Abu Dhabi — directly exploitable lead-lag for the algo.

2. **The dynamic behavior of evolving efficiency: Evidence from the UAE stock markets**
   - Charfeddine, Lanouar; Khediri, Karim Ben (and co-authors) — 2018
   - *The Quarterly Review of Economics and Finance* / North American Journal of Economics & Finance (Elsevier).
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1062976917303216
   - PAYWALLED (ScienceDirect).
   - Relevance: 4/5
   - Key findings: (a) Both ADX and DFM are **time-varying inefficient**, trending toward weak-form efficiency. (b) Efficiency improves after market-opening/reform episodes. (c) Inefficiency clusters around crises.
   - Why it matters: Time-varying efficiency means **flow-driven predictability is regime-dependent** — the algo's edge is larger in inefficient/stress windows and decays as the market matures.

3. **Investor herds and regime-switching: Evidence from Gulf Arab stock markets**
   - Balcilar, Mehmet; Demirer, Riza; Hammoudeh, Shawkat — 2013
   - *Journal of International Financial Markets, Institutions and Money* (Elsevier), vol. 23, pp. 295–321.
   - Link: https://www.sciencedirect.com/science/article/abs/pii/S1042443112000844 · RePEc: https://ideas.repec.org/a/eee/intfin/v23y2013icp295-321.html · SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2147709
   - PAYWALLED (ScienceDirect); SSRN working-paper version available.
   - Relevance: 4/5
   - Key findings: (a) Three regimes (low / high / crash volatility) in Abu Dhabi and Dubai. (b) **Herding appears in the crash regime** for UAE markets. (c) Cross-GCC herding is co-movement, not spillover.
   - Why it matters: Tells the algo **when** flow/price signals are reliable — herding breaks the flow→price mapping in crash regimes; trust it in calm regimes.

4. **Return and volatility spillovers between Dubai financial market and Abu Dhabi Stock Exchange in the UAE**
   - Alotaibi/(Hammoudeh-school authors) — 2012 (working / conference; see also published versions)
   - Working paper / RG record.
   - Link: https://www.researchgate.net/publication/233122688
   - PAYWALLED / RG-gated.
   - Relevance: 4/5
   - Key findings: (a) Bidirectional but **asymmetric** return/volatility spillover DFM↔ADX. (b) Dubai transmits more shock to Abu Dhabi than vice-versa. (c) Spillover intensifies in crises.
   - Why it matters: Reinforces the **intra-UAE Dubai→Abu Dhabi transmission** channel for relative-value flow trades between the two exchanges.

5. **Stock market liquidity: comparative analysis of the Abu Dhabi Stock Exchange and Dubai Financial Market**
   - (Maghyereh / Awartani school) — 2015
   - RG record.
   - Link: https://www.researchgate.net/publication/272471927
   - RG-gated.
   - Relevance: 4/5
   - Key findings: (a) **DFM is structurally more liquid** relative to size than ADX. (b) Liquidity is concentration-sensitive (few mega-caps dominate). (c) Liquidity dries up in stress.
   - Why it matters: Liquidity asymmetry tells the algo **where foreign flow actually transacts** — DFM gives cleaner flow signals; ADX index moves can be low-float artefacts.

6. **Return and volatility transmission between world oil prices and stock markets of the GCC countries**
   - Arouri, Mohamed El Hedi; Lahiani, Amine; Nguyen, Duc Khuong — 2011
   - *Economic Modelling* (Elsevier), vol. 28.
   - Link: https://www.researchgate.net/publication/227357351
   - PAYWALLED (Elsevier).
   - Relevance: 3/5 (GCC-wide but UAE-broken-out)
   - Key findings: (a) Significant oil↔GCC return & volatility transmission via VAR-GARCH. (b) **UAE shows weaker oil-volatility pass-through** than core oil exporters. (c) Spillovers are time-varying.
   - Why it matters: Confirms the UAE is **not a clean oil-beta proxy** — the algo should down-weight oil as a UAE flow driver vs other GCC.

7. **Volatility connectedness of GCC stock markets: how global oil price volatility drives volatility spillover in GCC stock markets?**
   - (Multiple authors) — 2022
   - *Environmental Science and Pollution Research* (Springer).
   - Link: https://link.springer.com/article/10.1007/s11356-022-23114-5 · OA: https://pmc.ncbi.nlm.nih.gov/articles/PMC9510561/
   - **OPEN ACCESS (PMC).**
   - Relevance: 3/5
   - Key findings: (a) Diebold-Yilmaz connectedness among GCC + oil. (b) **UAE and Saudi are net transmitters** within GCC; for volatility, oil→UAE link is weak (UAE an exception). (c) Connectedness spikes in crises.
   - Why it matters: UAE is a **GCC hub/net transmitter** — UAE flow shocks propagate regionally, useful for cross-country flow contagion modelling.

8. **Global pandemic crisis and risk contagion in GCC stock markets**
   - (Multiple authors) — 2022
   - *Journal of Behavioral and Experimental Finance* / PMC-indexed.
   - Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC9458538/
   - **OPEN ACCESS (PMC).**
   - Relevance: 3/5
   - Key findings: (a) Sharp contagion across GCC incl. UAE during COVID. (b) **Foreign-investor migration** amplified the 2020 drawdown. (c) Recovery was flow-led.
   - Why it matters: Documents a real **foreign-flow-driven crash & recovery** in UAE — a labelled event for backtesting the flow signal.

9. **Risk spillover from crude oil prices to GCC stock market returns: new evidence during the COVID-19 outbreak**
   - (Multiple authors) — 2022
   - PMC-indexed (Resources Policy / similar).
   - Link: https://pmc.ncbi.nlm.nih.gov/articles/PMC9760372/
   - **OPEN ACCESS (PMC).**
   - Relevance: 3/5
   - Key findings: (a) Oil→GCC risk spillover intensified in COVID. (b) UAE spillover sensitivity rose temporarily in the crisis. (c) Quantile/time-varying effects.
   - Why it matters: Shows the UAE oil-beta is **state-dependent** (low in calm, higher in crisis) — the algo should make oil-sensitivity regime-conditional.

10. **Herding behavior in the UAE stock markets during COVID-19: evidence using the CSAD approach**
    - (Business Perspectives authors) — 2021
    - *Investment Management and Financial Innovations* (Business Perspectives).
    - Link: https://businessperspectives.org/component/zoo/herding-behavior-in-the-uae-stock-markets-during-covid-19-evidence-using-the-csad-approach
    - **OPEN ACCESS (Business Perspectives).**
    - Relevance: 3/5
    - Key findings: (a) **Herding present in DFM/ADX during COVID** sell-off. (b) Herding stronger on down-days. (c) Behavioural, not fundamental, driver.
    - Why it matters: UAE-specific confirmation that **flow signals decouple from fundamentals in stress** — gate the algo accordingly.

11. **On the effect of herding behavior on dependence structure between stock markets: evidence from GCC countries**
    - (Authors incl. Demirer school) — 2018
    - *Borsa Istanbul Review* / Elsevier (ScienceDirect S2214635018300790).
    - Link: https://www.sciencedirect.com/science/article/abs/pii/S2214635018300790 · RG: https://www.researchgate.net/publication/326471486
    - PAYWALLED (ScienceDirect); RG copy.
    - Relevance: 3/5
    - Key findings: (a) Herding alters cross-GCC **dependence structure** (copula). (b) Stronger tail dependence under herding incl. UAE. (c) Time-varying.
    - Why it matters: Herding raises **tail co-movement** — important for sizing UAE flow trades against contagion risk.

12. **Stock price determinants on Abu Dhabi Securities Exchange: a Python-based OLS approach**
    - (Canadian University Dubai working paper) — recent
    - Link: https://www.cud.ac.ae/sites/default/files/pdf/Stock%20price%20determinants%20on%20Abu%20Dhabi%20Securities%20Exchange%20A%20Python-based%20OLS%20approach.pdf
    - **OPEN ACCESS (institutional PDF).**
    - Relevance: 3/5
    - Key findings: (a) PER and fundamentals explain ADX price levels. (b) Macro (rates, oil) secondary. (c) Sector concentration matters.
    - Why it matters: Baseline fundamental controls for an ADX flow-vs-price model (separate flow effect from earnings).

13. **Examining financial development / market efficiency (UAE focus)**
    - ASJP Economic Studies Journal — recent
    - Link: https://asjp.cerist.dz/en/downArticle/417/20/1/290440
    - **OPEN ACCESS (ASJP repository).**
    - Relevance: 2/5
    - Key findings: UAE financial-development & efficiency descriptive evidence; weak-form efficiency improving.
    - Why it matters: Background calibration of how "efficient" the venue is (edge size).

> **Known gap (opportunity):** There is **no strong published paper that directly regresses ADX/DFM foreign net-buy (the investor-type tape) on subsequent returns**. UAE literature stops at integration/efficiency/oil/herding. Building the foreign-net-buy → forward-return signal from ADX/DFM investor-category data is **original empirical territory** for Gravity.

---

## 5. ScienceDirect / paywalled queue

Fetch full text via institutional access; OA alternatives noted where they exist.

- Kapar, Olmo & Ghalayini (2020) "Financial integration in the UAE Stock Markets," *Finance Research Letters* — https://www.sciencedirect.com/science/article/abs/pii/S1544612319300492 — OA preprint: https://eprints.soton.ac.uk/432700/
- Charfeddine et al. (2018) "Dynamic behavior of evolving efficiency: UAE," *Physica A / QREF* — https://www.sciencedirect.com/science/article/abs/pii/S1062976917303216
- Balcilar, Demirer & Hammoudeh (2013) "Investor herds and regime-switching: Gulf Arab markets," *JIFMIM* — https://www.sciencedirect.com/science/article/abs/pii/S1042443112000844 — SSRN WP: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2147709
- Arouri, Lahiani & Nguyen (2011) "Return/volatility transmission oil↔GCC," *Economic Modelling* — https://www.researchgate.net/publication/227357351
- "Herding & dependence structure: GCC" (2018), *Borsa Istanbul Review* — https://www.sciencedirect.com/science/article/abs/pii/S2214635018300790
- Dynamic spillovers oil↔GCC (2012), *Energy Economics* — https://www.sciencedirect.com/science/article/abs/pii/S0140988312003222
- DFM↔ADX return/volatility spillover (2012) — https://www.researchgate.net/publication/233122688 (RG-gated)
- ADX/DFM liquidity comparison (2015) — https://www.researchgate.net/publication/272471927 (RG-gated)
